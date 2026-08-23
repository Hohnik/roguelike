import engine as _engine
import entity as _entity


class BaseComponent:
    entity: "_entity.Entity"  # Owning entity instance

    @property
    def engine(self) -> "_engine.Engine":
        return self.entity.gamemap.engine
