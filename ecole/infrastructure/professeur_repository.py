import json, os

class ProfesseurRepository:
    def __init__(self, file_path=None):
        self.file_path = file_path or os.path.join(os.path.dirname(__file__), "db", "professeurs.json")
     
    def lister_tous_les_professeurs(self) -> list:
        """Renvoie la liste de tous les professeurs"""
        with open(self.file_path, encoding="utf-8") as f:
            professeurs = json.load(f)
        return professeurs
    
    def recuperer_professeur_par_id(self, prof_id: str):
        with open(self.file_path, "r", encoding="utf-8") as f:
            professeurs = json.load(f)
        for prof in professeurs:
            if prof["id"] == prof_id:
                return prof
        return None
    
