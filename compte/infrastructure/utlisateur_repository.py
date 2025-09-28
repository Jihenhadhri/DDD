import json
import os
from compte.domain.repository.utilisateur_repository_interface import UserRepositoryInterface
from compte.domain.entite.utilisateur_entite import UserEntity

DB_PATH = os.path.join(os.path.dirname(__file__), "db", "utilisateurs.json")

class UtilisateurRepository(UserRepositoryInterface):

    def __init__(self):
        # Crée le dossier db/ si besoin
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

        # Crée le fichier JSON vide si besoin
        if not os.path.exists(DB_PATH):
            with open(DB_PATH, "w", encoding="utf-8") as f:
                json.dump({"utilisateurs": []}, f, ensure_ascii=False, indent=4)

    def _load_data(self) -> dict:
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_data(self, data: dict):
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def ajouter_utilisateur(self, user: UserEntity) -> None:
        data = self._load_data()
        data["utilisateurs"].append(user.__dict__)  # On stocke l'entité en dict
        self._save_data(data)

    def recuperer_utilisateur_par_id(self, user_id: int) -> UserEntity | None:
        data = self._load_data()
        for u in data["utilisateurs"]:
            if u["id"] == user_id:
                return UserEntity(**u)
        return None

    def recuperer_utilisateur_par_email(self, email: str) -> UserEntity | None:
        data = self._load_data()
        for u in data["utilisateurs"]:
            if u["email"] == email:
                return UserEntity(**u)
        return None

    def lister_tous_les_utilisateurs(self) -> list[UserEntity]:
        data = self._load_data()
        return [UserEntity(**u) for u in data["utilisateurs"]]
