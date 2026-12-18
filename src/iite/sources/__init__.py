"""Shared provider lifecycle contracts.

Ordinary OpenAI-compatible vendors are immutable profiles. Concrete adapter
classes exist only for providers with stateful or algorithmic behavior.
"""

from .source_base import IITEBaseSource, IITESourceConfig

__all__ = [
    "IITEBaseSource",
    "IITESourceConfig",
]
