from unittest.mock import MagicMock
from ecole.usecases.obtention_diplome_eleve import CalculerDiplomeEleve

class TestCalculerDiplomeEleve:
    def test_diplome_obtenu(self):
        # GIVEN
        notes_data = {"Math": 15, "Informatique": 12}  # Moyenne > 10
        repo_notes = MagicMock()
        repo_notes.recuperer_notes_par_eleve = MagicMock(return_value=notes_data)
        usecase = CalculerDiplomeEleve(repo_notes)
        eleve_id = 1

        # WHEN
        result = usecase.execute(eleve_id)

        # THEN
        assert "a obtenu son diplôme" in result

    def test_diplome_non_obtenu(self):
        # GIVEN
        notes_data = {"Math": 8, "Informatique": 9}  # Moyenne < 10
        repo_notes = MagicMock()
        repo_notes.recuperer_notes_par_eleve = MagicMock(return_value=notes_data)
        usecase = CalculerDiplomeEleve(repo_notes)
        eleve_id = 2

        # WHEN
        result = usecase.execute(eleve_id)

        # THEN
        assert "n'a pas obtenu son diplôme" in result
