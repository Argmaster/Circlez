from __future__ import annotations

from contextlib import suppress
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Self

if TYPE_CHECKING:
    from types import TracebackType


@dataclass
class Workspace:
    workspace_temporary_directory: tempfile.TemporaryDirectory
    root_directory: Path
    current_working_directory: Path
    assets_directory: Path
    cubyz_directory: Path

    @classmethod
    def new(cls) -> Self:
        workspace_temporary_directory = tempfile.TemporaryDirectory()
        workspace_path = Path(workspace_temporary_directory.name).resolve()

        return cls(
            workspace_temporary_directory=workspace_temporary_directory,
            root_directory=workspace_path,
            current_working_directory=workspace_path,
            assets_directory=workspace_path / "assets",
            cubyz_directory=workspace_path / "cubyzDir",
        )

    def __enter__(self) -> Self:
        self.workspace_temporary_directory.__enter__()
        self.assets_directory.mkdir(parents=True, exist_ok=True)
        self.cubyz_directory.mkdir(parents=True, exist_ok=True)
        return self

    def __exit__(
        self,
        exc: type[BaseException] | None,
        value: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        with suppress(PermissionError):
            self.workspace_temporary_directory.cleanup()

    @property
    def saves_directory(self) -> Path:
        return self.cubyz_directory / "saves"

    @property
    def log_file(self) -> Path:
        return self.current_working_directory / "logs" / "latest.log"
