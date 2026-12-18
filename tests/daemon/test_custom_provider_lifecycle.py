import asyncio

import pytest

from iite.config.custom_sources import (
    CustomProviderDefinition,
)
from iite.config.iite_settings import IITESettings
from iite.daemon.source_manager import (
    IITESourceManager,
)
from iite.engine.iite_catalog import (
    read_model_catalog,
)
from iite.engine.model_metadata import (
    ProviderModelInfo,
)
from iite.sources.admission_policy import (
    ProviderAdmissionLimits,
)
from iite.sources.admission_registry import (
    ProviderAdmissionRegistry,
)
from iite.sources.custom_source import CustomProvider
from iite.sources.runtime import IITESourceRuntime
from tests.daemon.test_provider_manager import FakeRuntime, RuntimeFactory

pytestmark = pytest.mark.asyncio
ID = "custom_" + "a" * 32


def settings(**changes: object):
    definition = CustomProviderDefinition.model_validate(
        {
            "provider_id": ID,
            "display_name": "Gateway",
            "base_url": "https://example.org/v1",
            **changes,
        }
    )
    return IITESettings(custom_providers=(definition,))


async def commit():
    pass


async def test_runtime_constructs_one_custom_owner_lazily() -> None:
    runtime = IITESourceRuntime(
        settings(model_ids=["manual"]),
        ProviderAdmissionRegistry(
            ProviderAdmissionLimits.from_settings(settings(model_ids=["manual"]))
        ),
    )
    try:
        assert not runtime.is_cached(ID)
        one, two = await asyncio.gather(
            runtime.resolve_provider(ID), runtime.resolve_provider(ID)
        )
        assert one is two and isinstance(one, CustomProvider)
        assert {info.model_id for info in await one.list_model_infos()} == {"manual"}
    finally:
        await runtime.cleanup()


async def test_manual_inventory_is_immediate_and_does_not_construct_client() -> None:
    factory = RuntimeFactory()
    manager = IITESourceManager(settings(model_ids=["manual"]), runtime_factory=factory)
    try:
        catalog = read_model_catalog(manager)
        assert any(
            item.provider_model_ref == f"{ID}/manual"
            and item.display_name == "Gateway/manual"
            for item in catalog.models
        )
        await manager.refresh_provider(ID)
        factory.runtimes[0].provider.list_model_infos.assert_not_called()
    finally:
        await manager.close()


async def test_changed_endpoint_cannot_inherit_catalog_but_rename_can() -> None:
    factory = RuntimeFactory()
    release = asyncio.Event()

    async def wait():
        await release.wait()
        return frozenset()

    def blocked(
        settings: IITESettings,
        admission_registry: ProviderAdmissionRegistry,
        history_cache: object = None,
    ):
        runtime = factory(settings, admission_registry)
        assert isinstance(runtime, FakeRuntime)
        runtime.provider.list_model_infos.side_effect = wait
        return runtime

    manager = IITESourceManager(settings(), runtime_factory=blocked)
    manager.cache_model_infos(ID, [ProviderModelInfo("old")])
    try:
        await manager.replace(settings(display_name="Renamed"), commit=commit)
        assert manager.cached_model_info(ID, "old") is not None
        lease = await manager.acquire()
        await manager.replace(
            settings(base_url="https://other.example/v2"), commit=commit
        )
        assert manager.cached_model_info(ID, "old") is None
        retained = lease.settings.custom_provider(ID)
        assert retained is not None and retained.base_url == "https://example.org/v1"
        await lease.release()
        assert factory.runtimes[-2].cleanup_calls == 1
    finally:
        release.set()
        await manager.close()
