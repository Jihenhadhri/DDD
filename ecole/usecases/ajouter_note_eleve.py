
class AjouterNoteEleve:
    def __init__(self, notes_repository):
        self.notes_repository = notes_repository

    def execute(self, eleve_id: int, matiere: str, note: float) -> None:
        """Ajoute ou modifie une note pour un élève"""
        self.notes_repository.ajouter_note(eleve_id, matiere, note)

