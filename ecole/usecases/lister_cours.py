class ListerCours:
    def __init__(self, cours_repository, professeur_repository):
        self.cours_repository = cours_repository
        self.professeur_repository = professeur_repository

    def execute(self):
        cours = self.cours_repository.lister_tous_les_cours()
        professeurs = self.professeur_repository.lister_tous_les_professeurs()

        resultat_cours = []
        for c in cours:
            prof = self.professeur_repository.recuperer_professeur_par_id(c["professeur_id"])
            prof_nom = f"{prof['nom']} {prof['prenom']}" if prof else "Inconnu"
            resultat_cours.append({
                "cours": c["nom"],
                "code": c["code"],
                "professeur": prof_nom
            })

        return {
            "cours": resultat_cours,
            "professeurs": professeurs
        }
