"""Anthropic token-count API product flow."""

from fastapi import HTTPException
from loguru import logger

from iite.config.iite_settings import IITESettings
from iite.core.anthropic import (
    NativeTokenCountRequest,
    TokenCountRequest,
    TokenCountResponse,
    anthropic_request_snapshot,
    get_token_count,
)
from iite.core.diagnostics import safe_exception_message
from iite.core.trace import trace_event
from iite.engine.errors import ApplicationError
from iite.engine.iite_executor import TokenCounter
from iite.engine.iite_router import (
    IITETokenRouter,
    ResolvedModelRoute,
)
from iite.gateway.request_errors import (
    http_status_for_unexpected_api_exception,
    log_unexpected_api_exception,
    require_non_empty_messages,
)
from iite.gateway.request_ids import new_request_id


class TokenCountHandler:
    """Handle Anthropic-compatible token count requests."""

    def __init__(
        self,
        settings: IITESettings,
        *,
        model_router: IITETokenRouter | None = None,
        token_counter: TokenCounter = get_token_count,
    ) -> None:
        self._settings = settings
        self._model_router = model_router or IITETokenRouter(settings)
        self._token_counter = token_counter

    def count(
        self,
        request_data: TokenCountRequest | NativeTokenCountRequest,
        *,
        request_id: str | None = None,
        resolved: ResolvedModelRoute | None = None,
    ) -> TokenCountResponse:
        """Count tokens for a request after applying configured model routing."""
        request_id = request_id or new_request_id()
        with logger.contextualize(request_id=request_id):
            try:
                require_non_empty_messages(request_data.messages)
                routed = self._model_router.resolve_token_count_request(
                    request_data, resolved=resolved
                )
                tokens = self._token_counter(
                    routed.request.messages, routed.request.system, routed.request.tools
                )
                trace_event(
                    stage="routing",
                    event="iite.gateway.route.resolved",
                    source="api",
                    request_id=request_id,
                    kind="count_tokens",
                    provider_id=routed.resolved.primary.provider_id,
                    provider_model=routed.resolved.primary.provider_model,
                    provider_model_ref=routed.resolved.primary.provider_model_ref,
                    gateway_model=routed.resolved.original_model,
                )
                trace_event(
                    lambda: {
                        "snapshot": {
                            **anthropic_request_snapshot(routed.request),
                            "model": routed.resolved.original_model,
                        }
                    },
                    stage="ingress",
                    event="iite.gateway.count_tokens.completed",
                    source="api",
                    request_id=request_id,
                    message_count=len(routed.request.messages),
                    input_tokens=tokens,
                )
                return TokenCountResponse(input_tokens=tokens)
            except ApplicationError:
                raise
            except Exception as exc:
                log_unexpected_api_exception(
                    self._settings,
                    exc,
                    context="COUNT_TOKENS_ERROR",
                    request_id=request_id,
                )
                raise HTTPException(
                    status_code=http_status_for_unexpected_api_exception(exc),
                    detail=safe_exception_message(exc),
                ) from exc
