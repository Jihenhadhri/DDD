from compte.domain.repository.utilisateur_repository_interface import UserRepositoryInterface

class AuthentifierUtilisateurUseCase:
    def __init__(self, repository: UserRepositoryInterface):
        self.repository = repository

    def execute(self, email: str, mot_de_passe: str) -> bool:
        user = self.repository.recuperer_utilisateur_par_email(email)
        if not user:
            return False
        return user.verifier_mot_de_passe(mot_de_passe)
