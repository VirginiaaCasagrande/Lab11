from dataclasses import dataclass

@dataclass
class Tratta:
    id_stazione1 : int
    id_stazione2 : int

    def __str__(self):
        return f'{self.id_stazione1} - {self.id_stazione2}'

