from abc import ABC, abstractmethod
from compte.domain.entite.utilisateur_entite import UserEntity

class UserRepositoryInterface(ABC):

    @abstractmethod
    def ajouter_utilisateur(self, user: UserEntity) -> None:
        """Ajoute un nouvel utilisateur"""
        pass

    @abstractmethod
    def recuperer_utilisateur_par_id(self, user_id: int) -> UserEntity | None:
        pass

    @abstractmethod
    def recuperer_utilisateur_par_email(self, email: str) -> UserEntity | None:
        pass

    @abstractmethod
    def lister_tous_les_utilisateurs(self) -> list[UserEntity]:
        pass
