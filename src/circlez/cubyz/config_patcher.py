from __future__ import annotations

from typing import TYPE_CHECKING, Any

from circlez import zon
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from pathlib import Path


class ConfigPatcher:
    def __init__(self, overrides: dict[str, Any]) -> None:
        self.overrides = overrides

    def get_config_location(self, cubyz: Cubyz, workspace: Workspace) -> Path:
        raise NotImplementedError

    def get_config(self, _cubyz: Cubyz, _workspace: Workspace) -> dict[str, Any]:
        return self.overrides

    def setup(self, cubyz: Cubyz, workspace: Workspace) -> None:
        self.patch_config(
            self.get_config_location(cubyz, workspace),
            self.get_config(cubyz, workspace),
        )

    def patch_config(self, location: Path, config: dict[str, Any]) -> None:
        with location.open("w") as file:
            zon.dump(config, file)

    def teardown(self, cubyz: Cubyz, workspace: Workspace) -> None: ...
