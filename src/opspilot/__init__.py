"""OpsPilot AI package."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("opspilot-ai")
except PackageNotFoundError:  # pragma: no cover - fallback only if uninstalled
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
