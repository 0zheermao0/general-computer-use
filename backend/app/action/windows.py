import subprocess
import tempfile
import types

try:
    import pyautogui as _pyautogui  # type: ignore[import-untyped]

    _pyautogui_mod: types.ModuleType | None = _pyautogui
except ImportError:
    _pyautogui_mod = None

from .base import ActionAdapter, ActionResult, Platform, Point, Region, WindowTarget


class WindowsActionAdapter(ActionAdapter):
    platform = Platform.WINDOWS

    def focus_window(self, target: WindowTarget) -> ActionResult:
        try:
            title = target.title or target.app_name
            if not title:
                return ActionResult(
                    success=False,
                    action="focus_window",
                    detail="No title or app_name provided in target",
                )
            script = (
                f"$wnd = Get-Process | Where-Object {{$_.MainWindowTitle -like '*{title}*'}} "
                f"| Select-Object -First 1; "
                f"if ($wnd) {{ "
                f"Add-Type -AssemblyName Microsoft.VisualBasic; "
                f"[Microsoft.VisualBasic.Interaction]::AppActivate($wnd.Id) "
                f"}} else {{ exit 1 }}"
            )
            result = subprocess.run(
                ["powershell", "-NonInteractive", "-Command", script],
                capture_output=True,
                text=True,
                timeout=10,
            )
            if result.returncode == 0:
                return ActionResult(
                    success=True,
                    action="focus_window",
                    detail=f"Focused window matching '{title}'",
                )
            return ActionResult(
                success=False,
                action="focus_window",
                detail=f"Window matching '{title}' not found (rc={result.returncode}): {result.stderr.strip()}",
            )
        except Exception as e:
            return ActionResult(success=False, action="focus_window", detail=str(e))

    def capture_screenshot(self, region: Region | None = None) -> ActionResult:
        try:
            if _pyautogui_mod is None:
                return ActionResult(
                    success=False,
                    action="capture_screenshot",
                    detail="pyautogui is not installed",
                )
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
                path = tmp.name
            if region is not None:
                screenshot = _pyautogui_mod.screenshot(
                    region=(region.x, region.y, region.width, region.height)
                )
            else:
                screenshot = _pyautogui_mod.screenshot()
            screenshot.save(path)
            return ActionResult(
                success=True,
                action="capture_screenshot",
                detail=path,
            )
        except Exception as e:
            return ActionResult(success=False, action="capture_screenshot", detail=str(e))

    def click(self, point: Point, double: bool = False) -> ActionResult:
        try:
            if _pyautogui_mod is None:
                return ActionResult(
                    success=False,
                    action="double_click" if double else "click",
                    detail="pyautogui is not installed",
                )
            if double:
                _pyautogui_mod.doubleClick(point.x, point.y)
                return ActionResult(
                    success=True,
                    action="double_click",
                    detail=f"Double-clicked at ({point.x}, {point.y})",
                )
            _pyautogui_mod.click(point.x, point.y)
            return ActionResult(
                success=True,
                action="click",
                detail=f"Clicked at ({point.x}, {point.y})",
            )
        except Exception as e:
            action = "double_click" if double else "click"
            return ActionResult(success=False, action=action, detail=str(e))

    def type_text(self, text: str) -> ActionResult:
        try:
            if _pyautogui_mod is None:
                return ActionResult(
                    success=False,
                    action="type_text",
                    detail="pyautogui is not installed",
                )
            _pyautogui_mod.typewrite(text, interval=0.02)
            return ActionResult(
                success=True,
                action="type_text",
                detail=f"Typed {len(text)} characters",
            )
        except Exception as e:
            return ActionResult(success=False, action="type_text", detail=str(e))

    def press_hotkey(self, *keys: str) -> ActionResult:
        try:
            if _pyautogui_mod is None:
                return ActionResult(
                    success=False,
                    action="press_hotkey",
                    detail="pyautogui is not installed",
                )
            _pyautogui_mod.hotkey(*keys)
            return ActionResult(
                success=True,
                action="press_hotkey",
                detail=f"Pressed hotkey: {'+'.join(keys)}",
            )
        except Exception as e:
            return ActionResult(success=False, action="press_hotkey", detail=str(e))
