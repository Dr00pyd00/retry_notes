
'''
    Je cree une dataclass Note, elle sert a recevoir les data de la DB,
    les instancies pour mieux les gerer en python.
    - slots: impossible d'ajouter des attributs 
    - frozen: impossible de modifier les donnees 

'''

from dataclasses import dataclass
from datetime import datetime 

MAX_LEN_TITLE = 30

@dataclass(slots=True, frozen=True)
class Note:
    '''
    Create a Note instance.
    ARGS:
        - `id` (int): id of the note instance 
        - `text` (str): content of the note 
    PROPERTIES:
        - `.title`: return at most MAX_LEN_TITLE of the first line of *text*
    '''
    id: int 
    text: str 
    created_at: datetime

    @property 
    def title(self):
        first_line = self.text.splitlines()[0] 
        if len(first_line) > MAX_LEN_TITLE:
            return first_line[: MAX_LEN_TITLE -1 ] + ' ...'
        else:
            return first_line


