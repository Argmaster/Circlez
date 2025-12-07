from __future__ import annotations

import os
from typing import TYPE_CHECKING

import pytest

import circlez
import circlez.config
from circlez.cubyz.cubyz import Cubyz

if TYPE_CHECKING:
    from _pytest.fixtures import SubRequest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--repository",
        action="store",
        default=os.environ.get(
            "CUBYZ_REPOSITORY", circlez.config.CIRCLEZ_CONFIG.get("repository")
        ),
        help="Path to Cubyz repository",
    )


@pytest.fixture(scope="session")
def cubyz(request: SubRequest) -> Cubyz:
    repository_path = request.config.getoption("--repository")
    if repository_path is None:
        message = (
            "To run Cubyz tests, you have to define a path to Cubyz repository to use "
            "with either --repository flag, CUBYZ_REPOSITORY environment variable or "
            'using "repository" key in circlez.json file.'
        )
        raise RuntimeError(message)

    return Cubyz.from_repository(repository=repository_path)
