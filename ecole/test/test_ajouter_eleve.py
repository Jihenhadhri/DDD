import pytest
from unittest.mock import MagicMock
from ecole.usecases.ajouter_eleve import AjouterEleve
from ecole.infrastructure.eleve_repository import EleveRepository

class TestAjouterEleve:
    def test_ajout_eleve(self):
        # GIVEN
        repo = EleveRepository()
        
        repo.recuperer_eleve_par_id = MagicMock(return_value=None)
        repo.ajouter_eleve = MagicMock()  

        usecase = AjouterEleve(repo)
        eleve = {"id": "1", "nom": "Jean", "prenom": "Dupont", "email": "jean@ecole.com"}

        # WHEN
        usecase.execute(eleve)

        # THEN
        # Vérifie que la méthode ajouter_eleve a bien été appelée avec l'élève fourni
        repo.ajouter_eleve.assert_called_once_with(eleve)
