from __future__ import annotations

from typing import TYPE_CHECKING, Any

from circlez.cubyz.config_patcher import ConfigPatcher
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from pathlib import Path


class LaunchConfig(ConfigPatcher):
    def __init__(self, config: dict[str, Any]) -> None:
        self.config = config

    def get_config_location(self, _cubyz: Cubyz, workspace: Workspace) -> Path:
        return workspace.root_directory / "launchConfig.zon"

    def get_config(self, _cubyz: Cubyz, workspace: Workspace) -> dict[str, Any]:
        config = {"cubyzDir": workspace.cubyz_directory.as_posix()}
        config.update(self.config)
        return config
