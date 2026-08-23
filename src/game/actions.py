from abc import ABC, abstractmethod
from typing import override

import engine as _engine
import entity as _entity


class Action(ABC):
    def __init__(self, entity: "_entity.Entity") -> None:
        super().__init__()
        self.entity: _entity.Entity = entity

    @property
    def engine(self) -> "_engine.Engine":
        """Return the engine this action belongs to."""
        return self.entity.gamemap.engine

    @abstractmethod
    def perform(self) -> None:
        """Perform this action with the objects needed to determine its scope.
        `self.engine` is the scope this action is being performed in.
        `entity` is the object performing the action.

        This method must be overridden by Action subclasses.
        """
        raise NotImplementedError()


class EscapeAction(Action):
    @override
    def perform(self) -> None:
        raise SystemExit()


class WaitAction(Action):
    @override
    def perform(self) -> None:
        pass


class ActionWithDirection(Action):
    def __init__(self, entity: "_entity.Entity", dx: int, dy: int):
        super().__init__(entity)

        self.dx: int = dx
        self.dy: int = dy

    @property
    def dest_xy(self) -> tuple[int, int]:
        """Returns this actions destination."""
        return self.entity.x + self.dx, self.entity.y + self.dy

    @property
    def blocking_entity(self) -> "_entity.Entity | None":
        """Return the blocking entity at this actions destination.."""
        return self.engine.game_map.get_blocking_entity_at_location(*self.dest_xy)

    @override
    def perform(self) -> None:
        raise NotImplementedError()


class MeleeAction(ActionWithDirection):
    @override
    def perform(self) -> None:
        target = self.blocking_entity
        if not target:
            return  # No entity to attack

        print(f"You kick the {target.name}, much to its annoyance!")


class MovementAction(ActionWithDirection):
    @override
    def perform(self) -> None:
        dest_x, dest_y = self.dest_xy

        if not self.engine.game_map.in_bounds(dest_x, dest_y):
            return  # Destination is out of bounds.
        if not self.engine.game_map.tiles["walkable"][dest_x, dest_y]:
            return  # Destination is blocked by a tile.
        if self.engine.game_map.get_blocking_entity_at_location(dest_x, dest_y):
            return  # Destination is blocked by entity.

        self.entity.move(self.dx, self.dy)


class BumpAction(ActionWithDirection):
    @override
    def perform(self) -> None:
        if self.blocking_entity:
            return MeleeAction(self.entity, self.dx, self.dy).perform()
        else:
            return MovementAction(self.entity, self.dx, self.dy).perform()
