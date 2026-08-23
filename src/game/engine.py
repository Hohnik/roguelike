import entity as _entity
import game_map as _game_map
import input_handlers as _input_handlers
from tcod.console import Console
from tcod.context import Context
from tcod.map import compute_fov


class Engine:
    game_map: "_game_map.GameMap"

    def __init__(self, player: "_entity.Entity"):
        self.event_handler: _input_handlers.EventHandler = _input_handlers.EventHandler(
            self
        )
        self.player: _entity.Entity = player

    def handle_enemy_turns(self) -> None:
        for entity in set(self.game_map.actors) - {self.player}:
            if entity.ai:
                entity.ai.perform()

    def update_fov(self) -> None:
        """Recompute the visible area based on the players point of view."""
        self.game_map.visible[:] = compute_fov(
            self.game_map.tiles["transparent"],
            (self.player.x, self.player.y),
            radius=8,
        )
        # If a tile is "visible" it should be added to "explored".
        self.game_map.explored |= self.game_map.visible

    def render(self, console: Console, context: Context) -> None:
        self.game_map.render(console)

        context.present(console)

        console.clear()
