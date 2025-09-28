from ecole.usecases.recuperer_informations_eleve import RecupererInformationEleve
from ecole.infrastructure.eleve_repository import EleveRepository
from ecole.usecases.ajouter_eleve import AjouterEleve
from ecole.infrastructure.notes_repository import NotesRepository
from ecole.usecases.recuperer_notes_eleve import RecupererNotesEleve
from ecole.usecases.ajouter_note_eleve import AjouterNoteEleve
from ecole.infrastructure.notes_repository import NotesRepository
from ecole.usecases.obtention_diplome_eleve import CalculerDiplomeEleve

from ecole.infrastructure.professeur_repository import ProfesseurRepository
from ecole.usecases.lister_cours import ListerCours
from ecole.infrastructure.cours_repository import CoursRepository


#if __name__ == "__main__":

    #infrastructure = EleveRepository()   # Ton repository concret
    #usecase = RecupererInformationEleve()  # Injection de dépendance
    #print(usecase.execute(1))  # Exécution du use case


repo = EleveRepository()

# Ajouter un élève uniquement s'il n'existe pas
nouvel_eleve = {"id": "13", "nom": "Jihen", "prenom": "Hadhri", "email": "HadhriJihen@gmail.com"}
try:
    AjouterEleve(repo).execute(nouvel_eleve)
    print("Élève ajouté :", nouvel_eleve)
except ValueError as e:
    print(e)

# Récupérer un élève
eleve = RecupererInformationEleve(repo).execute(11)
if eleve:
    print(f" Élève trouvé : {eleve['id']} - {eleve['nom']} {eleve['prenom']} ({eleve['email']})")
else:
    print("Élève introuvable")

#repo_notes = NotesRepository()
#usecase_notes = RecupererNotesEleve(repo_notes)

# Récupérer les notes de l'élève avec l'ID 3
#eleve_id = 3
#notes = usecase_notes.execute(eleve_id)

#if notes:
    #print(f"Notes de l'élève {eleve_id} : {notes}")
#else:
    #print(f"Aucun élève trouvé avec l'ID {eleve_id}")


repo_notes = NotesRepository()
usecase_notes = RecupererNotesEleve(repo_notes)
usecase_diplome = CalculerDiplomeEleve(repo_notes)

 # Ajouter ou modifier des notes

AjouterNoteEleve(repo_notes).execute(eleve_id=12, matiere="Informatique", note=10)
AjouterNoteEleve(repo_notes).execute(eleve_id=12, matiere="math", note=15)

notes = usecase_notes.execute(12)  # récupérer les notes de l'élève ID 11
print(notes)


usecase_diplome = CalculerDiplomeEleve(repo_notes)

resultat = usecase_diplome.execute(12)
print(resultat)


from ecole.infrastructure.cours_repository import CoursRepository

repo_cours = CoursRepository()
repo_prof = ProfesseurRepository()
#cours = repo_cours.lister_tous_les_cours()


usecase_lister = ListerCours(repo_cours, repo_prof)
data = usecase_lister.execute()

print("Cours :")
for c in data["cours"]:
    print(f"{c['cours']} ({c['code']}) - Professeur : {c['professeur']}")

