
import sqlite3

import pytest 

from app.models import Note 
from app.repository import NoteRepositry 
from tests.conftest import NOW_TEST



def test_add_note_get_return_same(repositry_test: NoteRepositry) -> None:
    created = repositry_test.add('test', NOW_TEST)
    fetched = repositry_test.get(created.id)

    assert created == fetched 


def test_get_valid_note(repositry_test: NoteRepositry, note1_test: Note) -> None:
    fetched = repositry_test.get(note1_test.id)

    assert fetched == note1_test 


def test_get_invalid_note_id(repositry_test: NoteRepositry) -> None:
    fetched = repositry_test.get(9999999)
    
    assert fetched is None


def test_delete_note_success(repositry_test: NoteRepositry, note1_test: Note) -> None:
    deleted = repositry_test.delete(note1_test.id) 
    
    assert deleted is True 


def test_delete_note_inexistant_id(repositry_test: NoteRepositry) -> None:
    deleted = repositry_test.delete(99999999)

    assert deleted is False 


def test_delete_all_notes_sucess(repositry_test: NoteRepositry, note1_test: Note, note2_test: Note) -> None:
    num_deleted = repositry_test.delete_all()

    assert num_deleted == 2 
    assert repositry_test.get_all() == [] 


def test_created_note_with_empty_text(repositry_test: NoteRepositry) -> None:
    with pytest.raises(sqlite3.IntegrityError):  # pourquoi cette error en particulier? 
        repositry_test.add('    ', created_at=NOW_TEST)








