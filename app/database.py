
from collections.abc import Generator
from pathlib import Path
from contextlib import contextmanager
import sqlite3

from app.errors import DatabaseError

IN_MEMORY = ':memory:' # tricks sqlite3 for base in RAM only ( for test ie )

MIGRATIONS: tuple[str,...] = (
        ''' 
        CREATE TABLE notes (
            id          INTEGER PRIMARY KEY,
            text        TEXT    NOT NULL CHECK (length(trim(text)) > 0),
            created_at  TEXT    NOT NULL
        )
        ''',
        )


@contextmanager
def open_database(path: Path | str ) -> Generator[sqlite3.Connection]:
    '''
    contextmanager for open the database:
        - check if path is for test or not (':memory:' sqlite3) 
        - row factory setup
        - make migrations if needed 
        - close conn at the end 

    ARGS:
        - `path` ( Path ): the path of DB, :memory: for tests 
    RETURNS:
        - a Generator that give connection of sqlite3 database 
    RAISES:
        - DatabaseError 
        - OSError 
    '''

    # opening + preparation  -------------------------
    try:
        if path != IN_MEMORY:
            # we not in the :memory: ( tests ) so w create the dir + file 
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        # create the conn to yield after 
        conn = sqlite3.connect(path) 
    except (OSError, sqlite3.Error) as e:
        raise DatabaseError(f'Impossible to open base {path} : {e}') from e 
    # setup Row + autoMigration + yield + safe close 
    try:
        conn.row_factory = sqlite3.Row # return data close like a dict 
        # now can call note['text']  not note[1] etc 
        _migrate(conn)
        yield conn 
    except sqlite3.Error as e:
        raise DatabaseError(f'database failed: {e}') from e 
    finally:
        conn.close()



def _migrate(conn: sqlite3.Connection) -> None:
    ''' 
    Take sqlite3.Connection and apply the migrations and setup the version mumber.
    ARGS:
        - `conn` (sqlite3.Connection) : connection to DB 
    '''
    # PRAGMA user_version is builtin sqlite3 that store a int 
    current_version: int = conn.execute('PRAGMA user_version').fetchone()[0]

    pending = MIGRATIONS[current_version:]  # we take only after the current user_version
    
    # one by one, the versions newers are executed and the version number is setup
    for version, sql_cmd in enumerate(pending, start=current_version + 1):
        with conn:
            conn.execute('BEGIN')
            conn.execute(sql_cmd)
            conn.execute(f'PRAGMA user_version = {version}')



