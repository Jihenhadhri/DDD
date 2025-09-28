# ecole/infrastructure/cours_repository.py
import json, os

class CoursRepository:
    def __init__(self):
        self.file_path = os.path.join(os.path.dirname(__file__), "db", "cours.json")

    def lister_tous_les_cours(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            raise ValueError(f"Le fichier {self.file_path} n'est pas un JSON valide")
        except FileNotFoundError:
            raise ValueError(f"Le fichier {self.file_path} est introuvable")
