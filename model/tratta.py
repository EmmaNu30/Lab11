from dataclasses import dataclass
import datetime

@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: datetime.time
    anno: int

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)