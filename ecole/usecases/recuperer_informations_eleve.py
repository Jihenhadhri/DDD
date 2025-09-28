from kink import inject 
from ecole.domain.entites.eleve_entite import EleveEntity
from ecole.domain.repository.eleve_repository_interface import EleveRepositoryInterface

@inject
class RecupererInformationEleve:
    def __init__(self, eleve_repository: EleveRepositoryInterface):
        self.eleve_repository = eleve_repository

    def execute(self, eleve_id: int) -> EleveEntity | dict | None:
        return self.eleve_repository.recuperer_eleve_par_id(eleve_id)