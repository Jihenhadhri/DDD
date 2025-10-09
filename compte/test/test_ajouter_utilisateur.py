import pytest
from compte.infrastructure.utlisateur_repository import UtilisateurRepository
from compte.usecases.ajouter_utilisateur import AjouterUtilisateurUseCase
import json

@pytest.fixture
def utilisateur_repo(tmp_path):
    """Fixture : crée un repo utilisateur avec un fichier JSON temporaire."""
    repo = UtilisateurRepository()
    fake_db = tmp_path / "utilisateurs.json"
    fake_db.write_text(json.dumps({"utilisateurs": []}, ensure_ascii=False, indent=4))
    repo.DB_PATH = str(fake_db)
    return repo


def test_ajouter_utilisateur_succes(utilisateur_repo):
    usecase = AjouterUtilisateurUseCase(utilisateur_repo)
    user = usecase.execute(4, "Sami", "Haddad", "sami@example.com", "5678", "eleve")

    assert user.email == "sami@example.com"
    assert utilisateur_repo.recuperer_utilisateur_par_email("sami@example.com") is not None
