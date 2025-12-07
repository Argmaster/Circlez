from __future__ import annotations

from contextlib import suppress
import subprocess
import time
from types import TracebackType
from typing import TYPE_CHECKING, Callable, Self

import psutil
import pyautogui

from circlez.cubyz.images import SINGLEPLAYER_BUTTON_IMAGE

if TYPE_CHECKING:
    from pyscreeze import Box

    from circlez.cubyz.scenario import Scenario


Seconds = float


class Controller:
    def __init__(self, scenario: Scenario) -> None:
        self.scenario = scenario

    def __enter__(self) -> Self:
        stderr_log = self.scenario.workspace.root_directory / "stderr.log"
        self._stderr = stderr_log.open("a+b", buffering=0)
        stdout_log = self.scenario.workspace.root_directory / "stdout.log"
        self._stdout = stdout_log.open("a+b", buffering=0)
        return self

    def __exit__(
        self,
        exc: type[BaseException] | None,
        value: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.wait_for_cubyz(timeout=10)
        self._stderr.close()
        self._stdout.close()

    def start_cubyz(self) -> None:
        self._cubyz = subprocess.Popen(
            [],
            executable=self.scenario.cubyz.executable,
            cwd=self.scenario.workspace.current_working_directory.as_posix(),
            stderr=self._stderr,
            stdout=self._stdout,
            stdin=None,
        )
        time.sleep(0.1)
        self._stderr_buffer = b""

    def stop_cubyz(self) -> None:
        self._cubyz.kill()

    def wait_for_contains(self, needle: str, timeout: Seconds) -> bool:
        needle_ = needle.encode("utf-8")

        def _() -> bool:
            self.fetch()
            return needle_ in self._stderr_buffer

        return self.wait_for(_, timeout)

    def fetch(self) -> None:
        self._stderr.seek(0)
        self._stderr_buffer = self._stderr_buffer + self._stderr.read()

    def wait_for(self, condition: Callable, timeout: Seconds) -> bool:
        while timeout > 0:
            if condition():
                return True

            time.sleep(0.1)
            timeout -= 0.1

        return False

    def wait_for_cubyz(self, timeout: float | None = None) -> int | None:
        try:
            return self._cubyz.wait(timeout)
        except subprocess.TimeoutExpired:
            return None

    def wait_for_main_menu(self, timeout: Seconds) -> Box | None:
        while timeout > 0:
            try:
                return pyautogui.locateOnScreen(SINGLEPLAYER_BUTTON_IMAGE.as_posix())
            except pyautogui.ImageNotFoundException:
                pass

            time.sleep(0.1)
            timeout -= 0.1

        msg = "Couldn't locate Cubyz main menu on the screen."
        raise AssertionError(msg)
