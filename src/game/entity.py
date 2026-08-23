import copy
from typing import Self

import game_map as _game_map
from components.ai import BaseAI
from components.fighter import Fighter


class Entity:
    """
    A generic object to represent players, enemies, items, etc.
    """

    gamemap: "_game_map.GameMap"

    def __init__(
        self,
        gamemap: "_game_map.GameMap | None" = None,
        x: int = 0,
        y: int = 0,
        char: str = "?",
        color: tuple[int, int, int] = (255, 255, 255),
        name: str = "<Unnamed>",
        blocks_movement: bool = False,
    ):
        self.x: int = x
        self.y: int = y
        self.char: str = char
        self.color: tuple[int, int, int] = color
        self.name: str = name
        self.blocks_movement: bool = blocks_movement
        if gamemap:
            # If gamemap isn't provided now then it will be set later.
            self.gamemap = gamemap
            gamemap.entities.add(self)

    def spawn(self, gamemap: "_game_map.GameMap", x: int, y: int) -> Self:
        """Spawn a copy of this instance at the given location."""
        clone = copy.deepcopy(self)
        clone.x = x
        clone.y = y
        clone.gamemap = gamemap
        gamemap.entities.add(clone)
        return clone

    def move(self, dx: int, dy: int) -> None:
        self.x += dx
        self.y += dy

    def place(self, x: int, y: int, gamemap: "_game_map.GameMap | None" = None) -> None:
        """Place this entity at a new location. Handles moving across GameMaps."""
        self.x = x
        self.y = y
        if gamemap:
            if hasattr(self, "gamemap"):  # Possibly uninitialized
                self.gamemap.entities.remove(self)

            self.gamemap = gamemap
            gamemap.entities.add(self)


class Actor(Entity):
    def __init__(
        self,
        *,
        x: int = 0,
        y: int = 0,
        char: str = "?",
        color: tuple[int, int, int] = (255, 255, 255),
        name: str = "<Unnamed>",
        ai_cls: type[BaseAI],
        fighter: Fighter,
    ):
        super().__init__(
            x=x,
            y=y,
            char=char,
            color=color,
            name=name,
            blocks_movement=True,
        )

        self.ai: BaseAI | None = ai_cls(self)

        self.fighter: Fighter = fighter
        self.fighter.entity = self

    @property
    def is_alive(self) -> bool:
        """Returns True as long as this actor can perform actions."""
        return bool(self.ai)
