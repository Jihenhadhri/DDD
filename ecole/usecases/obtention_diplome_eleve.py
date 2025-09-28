# ecole/usecases/calculer_diplome_eleve.py

class CalculerDiplomeEleve:
    def __init__(self, notes_repository):
        self.notes_repository = notes_repository

    def execute(self, eleve_id: int) -> str:
        notes = self.notes_repository.recuperer_notes_par_eleve(eleve_id)
        if not notes:
            return "Aucune note disponible pour cet élève"

        # Calculer la moyenne générale
        moyenne = sum(notes.values()) / len(notes)
        
        # Vérifier la réussite
        if moyenne >= 10:
            return f" L'élève {eleve_id} a obtenu son diplôme avec une moyenne de {moyenne:.2f}"
        else:
            return f" L'élève {eleve_id} n'a pas obtenu son diplôme, moyenne : {moyenne:.2f}"
