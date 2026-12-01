"""Local test fixture: the caller passes a server-authenticated user id."""
NOTES = {
    'a-1': {'id': 'a-1', 'owner_id': 'alice', 'text': 'Alice note'},
    'b-1': {'id': 'b-1', 'owner_id': 'bob', 'text': 'Bob note'},
}


def read_note(authenticated_user_id, note_id):
    if authenticated_user_id is None:
        raise PermissionError('authentication required')
    note = NOTES.get(note_id)
    if note is None or note['owner_id'] != authenticated_user_id:
        raise LookupError('not found')
    return dict(note)
