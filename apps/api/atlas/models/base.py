from __future__ import annotations

from atlas.database.base import Base, UUIDTimestampMixin


class AtlasModel(UUIDTimestampMixin, Base):
    __abstract__ = True
