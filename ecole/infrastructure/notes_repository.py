# ecole/infrastructure/notes_repository.py
import json, os

class NotesRepository:

    def __init__(self, file_path=None):
        self.file_path = file_path or os.path.join(os.path.dirname(__file__), "db", "notes.json")

    def _charger_json(self):
        """Lit le fichier JSON et retourne la liste des notes"""
        if not os.path.exists(self.file_path):
            return []
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _sauver_json(self, data):
        """Sauvegarde la liste des notes dans le JSON"""
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    # méthode pour récupérer les notes d'un élève
    def recuperer_notes_par_eleve(self, eleve_id: int) -> dict | None:
        data = self._charger_json()
        for item in data:
            if int(item["eleve_id"]) == int(eleve_id):
                return item["notes"]
        return None

   
    def ajouter_note(self, eleve_id: int, matiere: str, note: float) -> None:
        """Ajouter ou modifier une note pour une matière"""
        data = self._charger_json()
        for item in data:
            if int(item["eleve_id"]) == int(eleve_id):
                item["notes"][matiere] = note
                self._sauver_json(data)
                return
         # Si l'élève n'existe pas encore
        data.append({"eleve_id": eleve_id, "notes": {matiere: note}})
        self._sauver_json(data)