"""Single production composition root for the IITE server."""

import os
from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING

from iite.channels.voice import Transcriber
from iite.config.api_keys import first_api_key
from iite.config.iite_settings import IITESettings
from iite.config.loader import ManagedConfigStore
from iite.config.logging_config import configure_logging
from iite.config.paths import (
    code_lock_path,
    iite_database_path,
    legacy_code_database_path,
    server_log_path,
)
from iite.core.async_tasks import run_sync_owned
from iite.engine.sessions import CodeService
from iite.gateway.gateway_ports import IITEGatewayServices
from iite.gateway.iite_app import create_iite_app
from iite.sources.adapters.github_copilot.auth import (
    CopilotAuthManager,
)
from iite.sources.adapters.openai_codex.auth import (
    OpenAIAuthManager,
)
from iite.sources.history_negotiation import (
    HistoryModeCache,
)
from iite.sources.runtime.runtime import (
    IITESourceRuntime,
    create_provider,
)
from iite.sources.source_base import (
    IITEBaseSource,
    IITESourceConfig,
)

if TYPE_CHECKING:
    from iite.sources.admission import ProviderAdmission
    from iite.sources.runtime.factory import (
        ProviderFactory,
    )

from .asgi import RuntimeASGIApp
from .codex_app_server import CodexHarnessFactory
from .codex_catalog import CodexModelCatalogPublisher
from .config_service import IITEConfigService
from .iite_runtime import IITERuntime, RestartCallback
from .sessions_sqlite import SQLiteCodeStore
from .source_manager import IITESourceManager
from .sqlite_database import SQLiteDatabase
from .web_tools.client import HTTPWebToolsClient


def build_iite_asgi_app(
    settings: IITESettings,
    restart_callback: RestartCallback | None = None,
) -> RuntimeASGIApp:
    """Construct the complete server application and its resource owner."""
    log_path = Path(os.getenv("LOG_FILE", server_log_path()))
    configure_logging(
        log_path,
        level=settings.log_level,
        verbose_third_party=settings.log_raw_api_payloads,
    )
    openai_auth = OpenAIAuthManager(proxy=settings.providers["openai"].proxy)
    copilot_auth = CopilotAuthManager()
    copilot_factory = partial(_load_copilot_provider, auth=copilot_auth)
    openai_factory = partial(_load_openai_provider, auth=openai_auth)
    provider_constructor = partial(
        create_provider,
        provider_loaders={
            "openai": openai_factory,
            "github_copilot": copilot_factory,
        },
    )
    runtime_factory = partial(
        IITESourceRuntime,
        provider_constructor=provider_constructor,
    )
    provider_manager = IITESourceManager(
        settings,
        runtime_factory=runtime_factory,
        connected_provider_ids=lambda: (
            *openai_auth.connected_provider_ids(),
            *copilot_auth.connected_provider_ids(),
        ),
        model_catalog_publisher=CodexModelCatalogPublisher(),
    )
    database = SQLiteDatabase(
        iite_database_path(), code_lock_path(), legacy_path=legacy_code_database_path()
    )
    code_service = CodeService(
        SQLiteCodeStore(database),
        CodexHarnessFactory(provider_manager),
    )
    runtime = IITERuntime(
        provider_manager,
        configuration=IITEConfigService(ManagedConfigStore()),
        code_service=code_service,
        database=database,
        transcriber=None,
        transcriber_factory=_create_transcriber,
        restart_callback=restart_callback,
        connected_accounts={"openai": openai_auth, "github_copilot": copilot_auth},
    )
    services = IITEGatewayServices(
        requests=provider_manager,
        admin=runtime,
        integrations=runtime.integrations,
        tasks=runtime,
        web_tools=HTTPWebToolsClient(),
        code=code_service,
    )
    return RuntimeASGIApp(create_iite_app(services), runtime)


def _load_openai_provider(*, auth: OpenAIAuthManager) -> ProviderFactory:
    from iite.sources.adapters.openai_codex.provider import (
        OpenAICodexProvider,
    )

    def construct(
        config: IITESourceConfig,
        _settings: IITESettings,
        admission: ProviderAdmission,
        history_cache: HistoryModeCache | None = None,
    ) -> IITEBaseSource:
        return OpenAICodexProvider(
            config, auth=auth, admission=admission, history_cache=history_cache
        )

    return construct


def _load_copilot_provider(*, auth: CopilotAuthManager) -> ProviderFactory:
    from iite.sources.adapters.github_copilot.provider import (
        GitHubCopilotProvider,
    )

    def construct(
        config: IITESourceConfig,
        _settings: IITESettings,
        admission: ProviderAdmission,
        history_cache: HistoryModeCache | None = None,
    ) -> IITEBaseSource:
        return GitHubCopilotProvider(
            config, auth=auth, admission=admission, history_cache=history_cache
        )

    return construct


async def _create_transcriber(settings: IITESettings) -> Transcriber | None:
    if not settings.voice_note_enabled:
        return None

    def load():
        if settings.whisper_device == "nvidia_nim":
            from iite.sources.adapters.nvidia_nim.voice import (
                NvidiaNimTranscriber,
            )

            return partial(
                NvidiaNimTranscriber,
                model=settings.whisper_model,
                api_key=_required_voice_key(
                    first_api_key(settings.providers["nvidia_nim"].api_keys)
                ),
            )
        from iite.channels.transcription import (
            TranscriptionService,
        )

        return partial(
            TranscriptionService,
            model=settings.whisper_model,
            device=settings.whisper_device,
            huggingface_api_key=first_api_key(
                settings.providers["huggingface"].api_keys
            ),
        )

    constructor = await run_sync_owned(load)
    return constructor()


def _required_voice_key(api_key: str | None) -> str:
    if api_key is None:
        raise AssertionError("NIM voice settings were not validated")
    return api_key
