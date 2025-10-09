import pytest
from compte.usecases.ajouter_utilisateur import AjouterUtilisateurUseCase

def test_ajouter_utilisateur_succes(utilisateur_repo):
    usecase = AjouterUtilisateurUseCase(utilisateur_repo)
    user = usecase.execute(4, "Sami", "Haddad", "sami@example.com", "5678", "eleve")

    assert user.email == "sami@example.com"
    assert utilisateur_repo.recuperer_utilisateur_par_email("sami@example.com") is not None
