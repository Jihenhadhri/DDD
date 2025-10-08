import pytest
from unittest.mock import MagicMock
from ecole.usecases.ajouter_note_eleve import AjouterNoteEleve

class TestAjouterNoteEleve:
    def test_ajouter_note(self):
        # GIVEN
        repo_notes = MagicMock()
        usecase = AjouterNoteEleve(repo_notes)
        eleve_id = 1
        matiere = "Math"
        note = 15.0

        # WHEN
        usecase.execute(eleve_id, matiere, note)

        # THEN
        repo_notes.ajouter_note.assert_called_once_with(eleve_id, matiere, note)
