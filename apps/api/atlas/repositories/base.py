from __future__ import annotations

from typing import Any


class Repository:
    """Base repository — session injected when database layer is connected."""

    def __init__(self, session: Any = None) -> None:
        self.session = session
