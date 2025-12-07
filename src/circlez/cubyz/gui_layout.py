from __future__ import annotations

from typing import TYPE_CHECKING, Any

from circlez.cubyz.config_patcher import ConfigPatcher
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from pathlib import Path


class GuiLayout(ConfigPatcher):
    def __init__(self, overrides: dict[str, Any]) -> None:
        self.overrides = overrides

    def get_config_location(self, _cubyz: Cubyz, workspace: Workspace) -> Path:
        return workspace.cubyz_directory / "gui_layout.zig.zon"

    def get_config(self, _cubyz: Cubyz, _workspace: Workspace) -> dict[str, Any]:
        return self.overrides
