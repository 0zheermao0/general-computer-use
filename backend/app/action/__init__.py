from .base import ActionAdapter, ActionResult, Platform, Point, Region, WindowTarget
from .macos import MacOSActionAdapter
from .windows import WindowsActionAdapter

__all__ = [
    "ActionAdapter",
    "ActionResult",
    "Platform",
    "Point",
    "Region",
    "WindowTarget",
    "WindowsActionAdapter",
    "MacOSActionAdapter",
]
