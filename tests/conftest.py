
from collections.abc import Generator
from datetime import UTC, datetime
import sqlite3

import pytest

from app.database import IN_MEMORY, open_database
from app.repository import NoteRepositry 
from app.models import Note

NOW_TEST = datetime(1989,12,24,12,12, tzinfo=UTC)

@pytest.fixture 
def conn_test() -> Generator[sqlite3.Connection]:
    with open_database(IN_MEMORY) as conn:
        yield conn 


@pytest.fixture 
def repositry_test(conn_test: sqlite3.Connection) -> NoteRepositry:
    return NoteRepositry(conn_test)
    

@pytest.fixture 
def note1_test(repositry_test: NoteRepositry) -> Note:
    return repositry_test.add('text note 1', NOW_TEST)

@pytest.fixture 
def note2_test(repositry_test: NoteRepositry) -> Note:
    return repositry_test.add('text note 2', NOW_TEST)






