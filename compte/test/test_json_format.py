import json
import pytest
from compte.infrastructure.utlisateur_repository import UtilisateurRepository

@pytest.fixture
def utilisateur_repo(tmp_path):
    db_path = tmp_path / "utilisateurs.json"
    repo = UtilisateurRepository()
    repo.DB_PATH = str(db_path)
    
    # Création d'un fichier JSON vide
    with open(db_path, "w", encoding="utf-8") as f:
        json.dump({"utilisateurs": []}, f)
    
    return repo

def test_json_format(utilisateur_repo):
    """Vérifie que le JSON du dépôt a bien la clé 'utilisateurs' et que c'est une liste"""
    with open(utilisateur_repo.DB_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert "utilisateurs" in data
    assert isinstance(data["utilisateurs"], list)
