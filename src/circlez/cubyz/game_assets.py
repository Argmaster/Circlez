from __future__ import annotations

import shutil
from typing import TYPE_CHECKING, Iterable, TypedDict

from circlez.cubyz.cubyz import Cubyz
from circlez.cubyz.workspace import Workspace

if TYPE_CHECKING:
    from typing_extensions import Required


class GameAssets:
    def __init__(self, rules: Iterable[AssetRule]) -> None:
        self.rules = tuple(rules)

    def setup(self, cubyz: Cubyz, workspace: Workspace) -> None:
        workspace.assets_directory.mkdir(parents=True, exist_ok=True)

        for rule in self.rules:
            rule.setup(cubyz, workspace)

    def teardown(self, cubyz: Cubyz, workspace: Workspace) -> None:
        for rule in self.rules:
            rule.teardown(cubyz, workspace)


class AssetRule:
    def setup(self, cubyz: Cubyz, workspace: Workspace) -> None: ...
    def teardown(self, cubyz: Cubyz, workspace: Workspace) -> None: ...


class CopyAll(AssetRule):
    def setup(self, cubyz: Cubyz, workspace: Workspace) -> None:
        shutil.copytree(
            cubyz.assets.as_posix(),
            workspace.assets_directory.as_posix(),
            dirs_exist_ok=True,
        )


class AdvancedGlob(TypedDict, total=False):
    pattern: Required[str]
    recursive: bool
    case_sensitive: bool


class GlobCopy(GameAssets):
    def __init__(self, globs: Iterable[str | AdvancedGlob]) -> None:
        def _(g: str | AdvancedGlob) -> AdvancedGlob:
            if isinstance(g, str):
                return {"pattern": g}
            return g

        self.globs = tuple(_(g) for g in globs)

    def setup(self, cubyz: Cubyz, workspace: Workspace) -> None:
        for cfg in self.globs:
            pattern = cfg["pattern"]
            case_sensitive = cfg.get("case_sensitive", True)

            if cfg.get("recursive", False):
                iterator = cubyz.assets.glob(
                    pattern=pattern, case_sensitive=case_sensitive
                )
            else:
                iterator = cubyz.assets.rglob(
                    pattern=pattern, case_sensitive=case_sensitive
                )

            for path in iterator:
                relative_path = path.relative_to(cubyz.assets)
                destination_path = workspace.assets_directory / relative_path
                shutil.copytree(
                    path.as_posix(), destination_path.as_posix(), dirs_exist_ok=True
                )
