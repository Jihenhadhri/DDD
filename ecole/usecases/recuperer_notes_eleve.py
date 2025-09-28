# ecole/usecases/recuperer_notes_eleve.py


class RecupererNotesEleve:
    def __init__(self, notes_repository):
        self.notes_repository = notes_repository

    def execute(self, eleve_id: int) -> dict | None:
        return self.notes_repository.recuperer_notes_par_eleve(eleve_id)
