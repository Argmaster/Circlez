from __future__ import annotations

import subprocess
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from circlez.cubyz.scenario import Scenario


class Controller:
    def run(self, scenario: Scenario) -> None:
        self.popen = subprocess.Popen(
            [],
            executable=scenario.cubyz.executable,
            cwd=scenario.workspace.current_working_directory.as_posix(),
        )
        self.popen.wait()

    def actions(self) -> None:
        pass
