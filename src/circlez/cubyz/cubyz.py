from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Self


@dataclass
class Cubyz:
    executable: Path
    assets: Path
    mods: Path

    @classmethod
    def from_repository(cls, repository: str) -> Self:
        repository_path = Path(repository).resolve()
        return cls(
            executable=repository_path / "zig-out" / "bin" / "Cubyz.exe",
            assets=repository_path / "assets",
            mods=repository_path / "mods",
        )
