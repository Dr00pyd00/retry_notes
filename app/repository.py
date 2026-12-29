

from datetime import datetime
import sqlite3

from app.models import Note


class NoteRepositry:
    '''
    Repositry for Note DB.
    ARGS:
        - `conn` ( sqlite3.Connection ): Connection for DB 
    METHODS:
        - `add` (text: str, created_at: datetime) -> Note: create and add new note, return Note. 
    '''

    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn 



    def add(self, text: str , created_at: datetime) -> Note:
        '''
        Add a note to the DB.
        ARGS:
            - `text` (str): the content of the note 
            - `created_at` (datetime): date of creation 
        RETURNS:
            - `Note` object contains the data of the note created.
        '''
        with self._conn:
            cursor = self._conn.execute(
                    'INSERT INTO notes (text,created_at) VALUES (?,?)',
                    (text, created_at.isoformat()),
                    )
        note_id = cursor.lastrowid 
        assert note_id is not None 
        return Note(id=note_id, text=text, created_at=created_at)



    def delete(self, id: int) -> bool:
        '''
        Delete a row by ID.
        ARGS:
            - `id` (int): the Note ID 
        RETURNS:
            - `True` if note deleted, else False.
        '''
        with self._conn:
            cursor = self._conn.execute(
                    'DELETE FROM notes WHERE id= ?', 
                    (id,),
                    )
        return cursor.rowcount > 0 

    

    def delete_all(self) -> int:
        '''
        Delete ALL rows of DB.
        RETURNS:
            - `numbers of rows deleted` (int)
        '''
        with self._conn:
            cursor = self._conn.execute(
                'DELETE FROM notes',
                )
        return cursor.rowcount 

        

    
    def get(self, id: int) -> Note | None:
        '''
        Take note id and return the not or None.
        ARGS:
            - `id` (int): note id 
        RETURNS:
            - `Note` object if exist else `None` 
        '''
        row = self._conn.execute(
                'SELECT id,text,created_at FROM notes WHERE id= ?',
                (id,),
                ).fetchone()
        return None if row is None else self._row_to_note(row)



    def get_all(self) -> list[Note]:
        '''
        Give ALL notes from DB.
        RETURNS:
            - `list[NOTE]`: all not *orderer by id* 
        '''

        rows = self._conn.execute(
                'SELECT id,text,created_at FROM notes ORDER BY id'
                ).fetchall()
        return [ self._row_to_note(row) for row in rows ]



    @staticmethod
    def _row_to_note(row: sqlite3.Row) -> Note:
        '''
        Take a sqlite3.Row and turn it into a Note object
        '''
        return Note(
                id=row['id'],
                text=row['text'],
                created_at=datetime.fromisoformat(row['created_at']),
                )
    


