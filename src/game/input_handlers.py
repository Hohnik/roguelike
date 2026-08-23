import actions as _actions
import engine as _engine
import tcod.event


class EventHandler:
    def __init__(self, engine: "_engine.Engine"):
        self.engine: _engine.Engine = engine

    def handle_events(self) -> None:
        for event in tcod.event.wait():
            action: _actions.Action | None = self.dispatch(event)

            if action is None:
                continue

            action.perform()

            self.engine.handle_enemy_turns()
            self.engine.update_fov()  # Update the FOV before the players next action.

    def dispatch(self, event: tcod.event.Event) -> "_actions.Action | None":
        """Turn an event into an action, or None if the event isn't handled."""
        match event:
            case tcod.event.Quit():
                raise SystemExit()
            case tcod.event.KeyDown(sym=key):
                return self.keydown(key)
            case _:
                return None

    def keydown(self, key: tcod.event.KeySym) -> "_actions.Action | None":
        action: _actions.Action | None = None
        player = self.engine.player

        if (
            key == tcod.event.KeySym.UP
            or key == tcod.event.KeySym.W
            or key == tcod.event.KeySym.K
        ):
            action = _actions.BumpAction(player, dx=0, dy=-1)
        elif (
            key == tcod.event.KeySym.DOWN
            or key == tcod.event.KeySym.S
            or key == tcod.event.KeySym.J
        ):
            action = _actions.BumpAction(player, dx=0, dy=1)
        elif (
            key == tcod.event.KeySym.LEFT
            or key == tcod.event.KeySym.A
            or key == tcod.event.KeySym.H
        ):
            action = _actions.BumpAction(player, dx=-1, dy=0)
        elif (
            key == tcod.event.KeySym.RIGHT
            or key == tcod.event.KeySym.D
            or key == tcod.event.KeySym.L
        ):
            action = _actions.BumpAction(player, dx=1, dy=0)

        elif key == tcod.event.KeySym.ESCAPE:
            action = _actions.EscapeAction(player)

        # No valid key was pressed
        return action
