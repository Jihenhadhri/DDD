from kink import inject 
from ecole.domain.entites.eleve_entite import EleveEntity
from ecole.domain.repository.eleve_repository_interface import EleveRepositoryInterface

@inject
class AjouterEleve:
    def __init__(self, eleve_repository: EleveRepositoryInterface):
        self.eleve_repository = eleve_repository

    def execute(self, eleve: dict) -> None:
        # règle métier simple : s’assurer que l’ID n’existe pas déjà
        if self.eleve_repository.recuperer_eleve_par_id(eleve["id"]):
            raise ValueError(f"Un élève avec l'ID {eleve['id']} existe déjà.")
        
        self.eleve_repository.ajouter_eleve(eleve)