from kink import di
from ecole.domain.repository.eleve_repository_interface import EleveRepositoryInterface
from ecole.infrastructure.eleve_repository import EleveRepository

di[EleveRepositoryInterface] = EleveRepository()