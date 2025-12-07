from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Self

from circlez.cubyz.controller import Controller
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.game_assets import GameAssets
from circlez.cubyz.game_settings import GameSettings
from circlez.cubyz.gui_layout import GuiLayout
from circlez.cubyz.launch_config import LaunchConfig
from circlez.cubyz.pregenerated_world import PregeneratedWorlds
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from types import TracebackType


class Scenario:
    def __init__(
        self,
        cubyz: Cubyz,
        launch_config: LaunchConfig,
        game_assets: GameAssets,
        game_settings: GameSettings,
        gui_layout: GuiLayout,
        pregenerated_world: PregeneratedWorlds,
    ) -> None:
        self.cubyz = cubyz
        self.launch_config = launch_config
        self.game_assets = game_assets
        self.game_settings = game_settings
        self.gui_layout = gui_layout
        self.pregenerated_world = pregenerated_world

        self.workspace: Workspace

    def __enter__(self) -> Self:
        self.workspace = Workspace.new().__enter__()

        self.launch_config.setup(self.cubyz, self.workspace)
        self.game_assets.setup(self.cubyz, self.workspace)
        self.game_settings.setup(self.cubyz, self.workspace)
        self.gui_layout.setup(self.cubyz, self.workspace)
        self.pregenerated_world.setup(self.cubyz, self.workspace)

        return self

    def __exit__(
        self,
        exc: type[BaseException] | None,
        value: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        assert self.workspace is not None

        self.launch_config.teardown(self.cubyz, self.workspace)
        self.game_assets.teardown(self.cubyz, self.workspace)
        self.game_settings.teardown(self.cubyz, self.workspace)
        self.gui_layout.teardown(self.cubyz, self.workspace)
        self.pregenerated_world.teardown(self.cubyz, self.workspace)

        result = self.workspace.__exit__(exc, value, tb)
        del self.workspace
        return result
