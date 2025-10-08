from unittest.mock import MagicMock
from ecole.usecases.recuperer_notes_eleve import RecupererNotesEleve

class TestRecupererNotesEleve:
    def test_recuperer_notes(self):
        # GIVEN
        notes_data = {"Math": 15, "Informatique": 18}
        repo_notes = MagicMock()
        repo_notes.recuperer_notes_par_eleve = MagicMock(return_value=notes_data)
        usecase = RecupererNotesEleve(repo_notes)
        eleve_id = 1

        # WHEN
        result = usecase.execute(eleve_id)

        # THEN
        assert result == notes_data
        repo_notes.recuperer_notes_par_eleve.assert_called_once_with(eleve_id)

