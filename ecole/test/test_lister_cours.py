from unittest.mock import MagicMock
from ecole.usecases.lister_cours import ListerCours

class TestListerCours:
    def test_lister_cours(self):
        # GIVEN
        cours_data = [{"id": 1, "nom": "Math", "code": "M101", "professeur_id": 1}]
        prof_data = [{"id": 1, "nom": "Alice", "prenom": "Durand"}]

        repo_cours = MagicMock()
        repo_cours.lister_tous_les_cours = MagicMock(return_value=cours_data)

        repo_prof = MagicMock()
        repo_prof.lister_tous_les_professeurs = MagicMock(return_value=prof_data)
        repo_prof.recuperer_professeur_par_id = MagicMock(return_value=prof_data[0])

        usecase = ListerCours(repo_cours, repo_prof)

        # WHEN
        result = usecase.execute()

        # THEN
        assert result["cours"][0]["cours"] == "Math"
        assert result["cours"][0]["professeur"] == "Alice Durand"
        repo_cours.lister_tous_les_cours.assert_called_once()
        repo_prof.lister_tous_les_professeurs.assert_called_once()
        repo_prof.recuperer_professeur_par_id.assert_called_once_with(1)
