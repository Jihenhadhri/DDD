from compte.domain.repository.utilisateur_repository_interface import UserRepositoryInterface

class VerifierDroitsUseCase:
    def __init__(self, repository: UserRepositoryInterface):
        self.repository = repository

    def execute(self, email: str, action: str) -> bool:
        user = self.repository.recuperer_utilisateur_par_email(email)
        if not user:
            return False

        # Définition des droits
        droits = {
            "admin": ["ajouter_utilisateur", "lister_utilisateurs", "supprimer_utilisateur"],
            "prof": ["consulter_cours", "lister_utilisateurs"],
            "eleve": ["consulter_profil", "modifier_profil"]
        }

        return action in droits.get(user.role, [])
