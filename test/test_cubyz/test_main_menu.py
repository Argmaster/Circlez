from __future__ import annotations

from circlez.cubyz.controller import Controller
from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.game_assets import MINIMAL_ASSET_GLOBS, CopyAll, GameAssets, GlobCopy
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
        GuiLayout(
            {
                "main": {
                    "relPos0": {"ratio": 0},
                    "relPos1": {"ratio": 0},
                }
            }
        ),
        PregeneratedWorlds([]),
    ) as scenario, Controller(scenario) as controller:
        controller.start_cubyz()

        assert controller.wait_for_contains("Framebuffer: 1280, 720", timeout=10)
        controller.wait_for_main_menu(timeout=10)

        controller.stop_cubyz()


def test_main_menu_start_minimal_assets(cubyz: Cubyz) -> None:
    with Scenario(
        cubyz,
        LaunchConfig({}),
        GameAssets([GlobCopy(MINIMAL_ASSET_GLOBS)]),
        GameSettings({"playerName": "test"}),
        GuiLayout(
            {
                "main": {
                    "relPos0": {"ratio": 0},
                    "relPos1": {"ratio": 0},
                }
            }
        ),
        PregeneratedWorlds([]),
    ) as scenario, Controller(scenario) as controller:
        controller.start_cubyz()

        assert controller.wait_for_contains("Framebuffer: 1280, 720", timeout=5)
        controller.wait_for_main_menu(timeout=5)

        controller.stop_cubyz()
