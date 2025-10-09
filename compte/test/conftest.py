import json
import pytest
from compte.infrastructure.utlisateur_repository import UtilisateurRepository
from compte.usecases.ajouter_utilisateur import AjouterUtilisateurUseCase

@pytest.fixture
def utilisateur_repo(tmp_path):
    """Dépôt utilisateur temporaire pour les tests"""
    db_path = tmp_path / "utilisateurs.json"
    repo = UtilisateurRepository()
    repo.DB_PATH = str(db_path)

    # initialisation JSON vide
    with open(db_path, "w", encoding="utf-8") as f:
        json.dump({"utilisateurs": []}, f)

    return repo

@pytest.fixture
def utilisateur_de_base(utilisateur_repo):
    """Utilisateur de test déjà ajouté"""
    usecase = AjouterUtilisateurUseCase(utilisateur_repo)
    return usecase.execute(
        id=1,
        prenom="Aya",
        nom="Hammami",
        email="aya@example.com",
        mot_de_passe="1234",
        role="eleve"
    )
