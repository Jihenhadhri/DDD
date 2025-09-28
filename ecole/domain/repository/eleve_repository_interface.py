from abc import abstractmethod, ABC

from ecole.domain.entites.eleve_entite import EleveEntity

class EleveRepositoryInterface(ABC):

    @abstractmethod
    def recuperer_eleve_par_id(self, id:int) -> EleveEntity:
        pass
    
    @abstractmethod
    def ajouter_eleve(self, eleve: dict) -> None:
        pass