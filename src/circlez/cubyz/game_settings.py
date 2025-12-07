from __future__ import annotations

from typing import Any

from circlez.cubyz.config_patcher import ConfigPatcher
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace


class GameSettings(ConfigPatcher):
    def __init__(self, overrides: dict[str, Any]) -> None:
        self.overrides = overrides

    def setup(self, _cubyz: Cubyz, workspace: Workspace) -> None:
        self.patch_config(
            workspace.cubyz_directory / "settings.zig.zon", self.overrides
        )
        self.patch_config(
            workspace.cubyz_directory / "debug_settings.zig.zon", self.overrides
        )
