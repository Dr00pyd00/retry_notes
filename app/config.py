
from collections.abc import Mapping
import os
from pathlib import Path
from dataclasses import dataclass 


APP_NAME = 'pynotes'
DB_FILENAME = 'notes.db'
DEFAULT_EDITORS: tuple[str,...] = ('nvim','vim','vi','nano')




@dataclass(frozen=True, slots=True)
class Config:
    '''
    App configuration calculated at the start of app.
    Attributes:
        - `db_path` (Path): complete path of the DB 
        - `editor` (str|None): command editor use for  app 
    '''

    db_path: Path 
    editor: str | None



def load_env(env: Mapping[str,str] | None = None ) -> Config:
    '''
    Get the config.
    RETURN:
        - `Config` (object): contains db_path and editor
    ARGS:
        - `env`: Mapping[str,str] or None 
    
    => If env is None thats take os.environ to work with.

    '''

    if env is None:
        env = os.environ  # list all env variables 

    if env.get('PYNOTES_DB'): 
        db_path =  Path(env['PYNOTES_DB']).expanduser()
    else:
        data_dir = env.get('XDG_DATA_HOME')  or str(Path.home() / '.local' / 'share') 
        db_path = Path(data_dir) / APP_NAME / DB_FILENAME 

        
    editor = env.get('EDITOR') or env.get('VISUAL') or None 

    return Config(db_path=db_path, editor=editor)






