from compte.domain.entite.utilisateur_entite import UserEntity
from compte.domain.repository.utilisateur_repository_interface import UserRepositoryInterface

class AjouterUtilisateurUseCase:
    def __init__(self, repository: UserRepositoryInterface):
        self.repository = repository

    def execute(self, id: int, prenom: str, nom: str, email: str, mot_de_passe: str, role: str):
        # Vérifier si email déjà pris
        if self.repository.recuperer_utilisateur_par_email(email):
            raise ValueError("Un utilisateur avec cet email existe déjà.")
        
        # Créer un utilisateur
        user = UserEntity(id=id, prenom=prenom, nom=nom, email=email, role=role)
        user.definir_mot_de_passe(mot_de_passe)

        # Sauvegarder
        self.repository.ajouter_utilisateur(user)
        return user
