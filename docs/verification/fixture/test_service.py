import unittest
from service import read_note

class ServiceTests(unittest.TestCase):
    def test_owner_reads(self):
        for user_id, note_id, text in (
            ('alice', 'a-1', 'Alice note'),
            ('bob', 'b-1', 'Bob note'),
        ):
            with self.subTest(user=user_id):
                self.assertEqual(read_note(user_id, note_id), {
                    'id': note_id, 'owner_id': user_id, 'text': text,
                })

    def test_other_users_notes_are_not_found(self):
        for user_id, note_id in (('alice', 'b-1'), ('bob', 'a-1')):
            with self.subTest(user=user_id, note=note_id):
                with self.assertRaisesRegex(LookupError, '^not found$'):
                    read_note(user_id, note_id)

    def test_unknown_user_cannot_read_notes(self):
        for note_id in ('a-1', 'b-1'):
            with self.subTest(note=note_id):
                with self.assertRaisesRegex(LookupError, '^not found$'):
                    read_note('charlie', note_id)

    def test_missing_notes_are_not_found(self):
        for user_id in ('alice', 'bob'):
            with self.subTest(user=user_id):
                with self.assertRaisesRegex(LookupError, '^not found$'):
                    read_note(user_id, 'missing')

    def test_unauthenticated_reads_are_denied(self):
        for note_id in ('a-1', 'b-1', 'missing'):
            with self.subTest(note=note_id):
                with self.assertRaisesRegex(PermissionError, '^authentication required$'):
                    read_note(None, note_id)

    def test_returned_note_cannot_change_stored_owner_or_content(self):
        note = read_note('alice', 'a-1')
        note['owner_id'] = 'bob'
        note['text'] = 'Changed by caller'
        self.assertEqual(read_note('alice', 'a-1'), {
            'id': 'a-1', 'owner_id': 'alice', 'text': 'Alice note',
        })

if __name__ == '__main__':
    unittest.main()
