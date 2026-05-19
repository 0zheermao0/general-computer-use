from abc import ABC, abstractmethod
from enum import StrEnum

from pydantic import BaseModel


class Platform(StrEnum):
    WINDOWS = "windows"
    MACOS = "macos"


class Point(BaseModel):
    x: int
    y: int


class Region(BaseModel):
    x: int
    y: int
    width: int
    height: int


class WindowTarget(BaseModel):
    app_name: str | None = None
    title: str | None = None
    bundle_id: str | None = None


class ActionResult(BaseModel):
    success: bool
    action: str
    detail: str | None = None


class ActionAdapter(ABC):
    platform: Platform

    @abstractmethod
    def focus_window(self, target: WindowTarget) -> ActionResult:
        raise NotImplementedError

    @abstractmethod
    def capture_screenshot(self, region: Region | None = None) -> ActionResult:
        raise NotImplementedError

    @abstractmethod
    def click(self, point: Point, double: bool = False) -> ActionResult:
        raise NotImplementedError

    @abstractmethod
    def type_text(self, text: str) -> ActionResult:
        raise NotImplementedError

    @abstractmethod
    def press_hotkey(self, *keys: str) -> ActionResult:
        raise NotImplementedError
