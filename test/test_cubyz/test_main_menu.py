from __future__ import annotations

from circlez.cubyz.controller import Controller
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.game_assets import CopyAll, GameAssets
from circlez.cubyz.game_settings import GameSettings
from circlez.cubyz.gui_layout import GuiLayout
from circlez.cubyz.launch_config import LaunchConfig
from circlez.cubyz.pregenerated_world import PregeneratedWorlds
from circlez.cubyz.scenario import Scenario


def test_main_menu_start(cubyz: Cubyz) -> None:
    with Scenario(
        cubyz,
        LaunchConfig({}),
        GameAssets([CopyAll()]),
        GameSettings({"playerName": "test"}),
        GuiLayout({}),
        PregeneratedWorlds([]),
    ) as scenario:
        Controller().run(scenario)
