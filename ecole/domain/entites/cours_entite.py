from dataclasses import dataclass

@dataclass
class CoursEntity:
    id:int
    nom:str
    code:str
    professeur_id:int

    def cours_est_toujours_enseigne_a_ecole(self, eleve:list): 
        for eleve in eleve: 
            if eleve.a_le_cours(self.id):  # on délègue la vérification à l'élève
                return True
            return False