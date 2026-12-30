


import sqlite3

from app.repository import NoteRepositry
from app.models import Note
from tests.conftest import NOW_TEST


def test_get_user_version(conn_test: sqlite3.Connection):
    with conn_test:
        num = conn_test.execute('PRAGMA user_version').fetchone()[0]
        assert num is not None
        assert type(num) is int 


def test_repo_1(repositry_test: NoteRepositry):
    note1: Note = repositry_test.add('test1 text', NOW_TEST)
    res_note1 = repositry_test.get(note1.id)

    assert note1 == res_note1 

def test_fixture_note1(repositry_test: NoteRepositry, note1_test: Note):
    note1: Note = repositry_test.add('test2 text', NOW_TEST)
    notes = repositry_test.get_all() 

    assert len(notes) == 2 







