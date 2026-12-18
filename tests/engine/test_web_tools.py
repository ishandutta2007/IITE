"""Application web-tool behavior through its explicit outbound capability."""

import asyncio
from collections.abc import AsyncIterator
from typing import override

import pytest

from iite.config.iite_settings import IITESettings
from iite.core.anthropic.models import (
    Message,
    MessagesRequest,
    Tool,
)
from iite.core.anthropic.tokens import TokenCounter
from iite.core.stream_output import StreamOutput
from iite.core.web_tools import WebFetchResult
from iite.engine.errors import InvalidRequestError
from iite.engine.iite_executor import IITESourceExecutor
from iite.engine.iite_router import IITETokenRouter
from iite.engine.web_tools.ports import (
    WebFetchEgressPolicy,
)
from iite.engine.web_tools.service import (
    WebToolService,
)
from tests.web_tools_support import StubWebToolsClient


async def _no_provider(_provider_id, _api_key_number):
    pytest.fail("This request must not resolve a provider")


def callback(*_: object):
    return 5


def _service(
    settings: IITESettings,
    client: StubWebToolsClient,
    *,
    token_counter: TokenCounter = callback,
):
    return WebToolService(
        settings=settings,
        client=client,
        executor=IITESourceExecutor(_no_provider),
        token_counter=token_counter,
    )


def _request(tool: str, *, typed: bool = True):
    return MessagesRequest(
        model="claude-sonnet",
        messages=[Message(role="user", content="https://example.com/")],
        tools=[
            Tool(
                name=tool,
                type=(
                    "web_fetch_20250910"
                    if tool == "web_fetch"
                    else "web_search_20250305"
                )
                if typed
                else None,
            )
        ],
        tool_choice={"type": "tool", "name": tool},
    )


async def _drain(body: AsyncIterator[StreamOutput]) -> str:
    return "".join([frame async for packet in body for frame in packet.frames])


def test_ordinary_client_tool_needs_no_web_or_token_work() -> None:
    settings = IITESettings()
    service = _service(
        settings,
        StubWebToolsClient(),
        token_counter=lambda *_: pytest.fail("Unhandled request counted tokens"),
    )
    routed = IITETokenRouter(settings).resolve_messages_request(
        _request("web_search", typed=False)
    )
    assert service.try_stream_messages(routed, request_id="req_unhandled") is None


def test_disabled_tool_fails_during_preparation() -> None:
    settings = IITESettings().model_copy(update={"enable_web_server_tools": False})
    service = _service(settings, StubWebToolsClient())
    routed = IITETokenRouter(settings).resolve_messages_request(_request("web_fetch"))
    with pytest.raises(InvalidRequestError, match="disabled"):
        service.try_stream_messages(routed, request_id="req_disabled")


@pytest.mark.asyncio
async def test_concurrent_requests_keep_their_own_egress_policy() -> None:
    entered, release = asyncio.Event(), asyncio.Event()

    class Client(StubWebToolsClient):
        def __init__(self):
            self.policies = []

        @override
        async def fetch(
            self, url: str, *, egress: WebFetchEgressPolicy
        ) -> WebFetchResult:
            self.policies.append(egress)
            if len(self.policies) == 2:
                entered.set()
            await release.wait()
            return WebFetchResult(
                url=url, title="page", media_type="text/plain", data="text"
            )

    client = Client()
    settings = [
        IITESettings().model_copy(
            update={
                "web_fetch_allow_private_networks": False,
                "web_fetch_allowed_schemes": "https",
            }
        ),
        IITESettings().model_copy(
            update={
                "web_fetch_allow_private_networks": True,
                "web_fetch_allowed_schemes": "http, https",
            }
        ),
    ]
    tasks = []
    try:
        for index, snapshot in enumerate(settings):
            service = _service(snapshot, client)
            body = service.try_stream_messages(
                IITETokenRouter(snapshot).resolve_messages_request(
                    _request("web_fetch")
                ),
                request_id=f"req_{index}",
            )
            assert body is not None
            tasks.append(asyncio.create_task(_drain(body)))
        await asyncio.wait_for(entered.wait(), 1)
        assert client.policies == [
            WebFetchEgressPolicy(False, frozenset({"https"})),
            WebFetchEgressPolicy(True, frozenset({"http", "https"})),
        ]
        release.set()
        outputs = await asyncio.gather(*tasks)
        assert all("web_fetch_tool_result" in output for output in outputs)
    finally:
        release.set()
        await asyncio.gather(*tasks, return_exceptions=True)
