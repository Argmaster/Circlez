from __future__ import annotations

import shutil
from typing import TYPE_CHECKING

from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from pathlib import Path


class PregeneratedWorlds:
    def __init__(self, worlds: list[Path]) -> None:
        self.worlds = worlds

    def setup(self, _cubyz: Cubyz, workspace: Workspace) -> None:
        workspace.saves_directory.mkdir(parents=True, exist_ok=True)

        for world in self.worlds:
            shutil.copytree(
                workspace.saves_directory.as_posix(),
                world.as_posix(),
                dirs_exist_ok=True,
            )

    def teardown(self, cubyz: Cubyz, workspace: Workspace) -> None: ...
