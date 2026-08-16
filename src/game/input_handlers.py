import tcod.event
from actions import Action, EscapeAction, MovementAction


class EventHandler(tcod.event.EventDispatch[Action]):
    def ev_quit(self, event: tcod.event.Quit) -> Action | None:
        raise SystemExit()

    def ev_keydown(self, event: tcod.event.KeyDown) -> Action | None:
        action: Action | None = None

        key = event.sym

        if (
            key == tcod.event.KeySym.UP
            or key == tcod.event.KeySym.W
            or key == tcod.event.KeySym.K
        ):
            action = MovementAction(dx=0, dy=-1)
        elif (
            key == tcod.event.KeySym.DOWN
            or key == tcod.event.KeySym.S
            or key == tcod.event.KeySym.J
        ):
            action = MovementAction(dx=0, dy=1)
        elif (
            key == tcod.event.KeySym.LEFT
            or key == tcod.event.KeySym.A
            or key == tcod.event.KeySym.H
        ):
            action = MovementAction(dx=-1, dy=0)
        elif (
            key == tcod.event.KeySym.RIGHT
            or key == tcod.event.KeySym.D
            or key == tcod.event.KeySym.L
        ):
            action = MovementAction(dx=1, dy=0)

        elif key == tcod.event.KeySym.ESCAPE:
            action = EscapeAction()

        # No valid key was pressed
        return action

    def ev_pixelsizechanged(self, event): ...

    def ev_clipboardupdate(self, event: tcod.event.ClipboardUpdate): ...
