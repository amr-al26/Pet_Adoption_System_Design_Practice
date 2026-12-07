from dataclasses import dataclass
import date as Date


@dataclass
class Pet:
    breed: str
    birthday: Date
    sex: str
    health: bool
    description: str
    _is_adopted: False

    def adopt(self):
        self._is_adopted = True

    def is_adoptable(self):
        return not self.is_adopted and self.health
