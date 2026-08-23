from collections.abc import Iterable, Iterator

import engine as _engine
import entity as _entity
import numpy as np  # type: ignore
import tile_types
from tcod.console import Console


class GameMap:
    def __init__(
        self,
        engine: "_engine.Engine",
        width: int,
        height: int,
        entities: Iterable["_entity.Entity"] = (),
    ):
        self.engine: _engine.Engine = engine
        self.width: int = width
        self.height: int = height
        self.entities: set[_entity.Entity] = set(entities)
        self.tiles: np.ndarray = np.full(
            (width, height), fill_value=tile_types.wall, order="F"
        )

        self.visible: np.ndarray = np.full(
            (width, height), fill_value=False, order="F"
        )  # Tiles the player can currently see
        self.explored: np.ndarray = np.full(
            (width, height), fill_value=False, order="F"
        )  # Tiles the player has seen before

    @property
    def actors(self) -> Iterator["_entity.Actor"]:
        """Iterate over this maps living actors."""
        yield from (
            entity
            for entity in self.entities
            if isinstance(entity, "_entity.Actor") and entity.is_alive
        )

    def get_blocking_entity_at_location(
        self, location_x: int, location_y: int
    ) -> "_entity.Entity | None":
        for entity in self.entities:
            if (
                entity.blocks_movement
                and entity.x == location_x
                and entity.y == location_y
            ):
                return entity
        return None

    def in_bounds(self, x: int, y: int) -> bool:
        """Return True if x and y are inside of the bounds of this map."""
        return 0 <= x < self.width and 0 <= y < self.height

    def render(self, console: Console) -> None:
        """
        Renders the map.

        If a tile is in the "visible" array, then draw it with the "light" colors.
        If it isn't, but it's in the "explored" array, then draw it with the "dark" colors.
        Otherwise, the default is "SHROUD".
        """
        console.rgb[0 : self.width, 0 : self.height] = np.select(
            condlist=[self.visible, self.explored],
            choicelist=[self.tiles["light"], self.tiles["dark"]],
            default=tile_types.SHROUD,
        )

        for entity in self.entities:
            # Only print entities that are in the FOV
            if self.visible[entity.x, entity.y]:
                _ = console.print(
                    x=entity.x, y=entity.y, text=entity.char, fg=entity.color
                )
