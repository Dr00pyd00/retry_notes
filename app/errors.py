

class NoteAppError(Exception):
    '''Global Error Class for the app'''




class NoteNotFoundError(NoteAppError):
    '''If a note is not found.  
    requires:
        - `id` of the note
    '''
    def __init__(self, note_id: int):
        self.note_id = note_id 
        super().__init__(f'Note with ID:{self.note_id} NOT FOUND.')


class EmptyNoteError(NoteAppError):
    '''If not is Empty'''


class DatabaseError(NoteAppError):
    '''Any problems about DB, access problem or corrompus data etc...'''



# Editor problems ----------------------------------------------------------------
class EditorError(NoteAppError):
    '''Editor Base Error Class for app'''

class EditorBadReturnCodeError(EditorError):
    '''If return code of editor is not 0'''

class EditorNotFound(EditorError):
    '''If no editor avaible'''
