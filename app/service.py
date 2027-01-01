

from collections.abc import Callable
from datetime import datetime, UTC

from app.errors import EmptyNoteError, NoteNotFoundError
from app.models import Note
from app.repository import NoteRepositry


def get_now_utc() -> datetime:
    '''return a datetime UTC based'''
    return datetime.now(UTC) 


class NoteService:

    def __init__(
            self, 
            repository: NoteRepositry,
            clock: Callable[[], datetime] = get_now_utc,
            ) -> None:

        self._repository = repository 
        self._clock = clock 


    def create(self, text: str) -> Note:
        cleaned = text.strip() 
        if not cleaned:
            raise EmptyNoteError
        return self._repository.add(text=cleaned, created_at=self._clock())

    
    def delete(self, id: int) -> None:
        if not self._repository.delete(id=id):
            raise NoteNotFoundError(note_id=id)



             
