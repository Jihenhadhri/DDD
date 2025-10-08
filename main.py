from ecole.infrastructure.eleve_repository import EleveRepository
from ecole.usecases.ajouter_eleve import AjouterEleve
from ecole.usecases.recuperer_informations_eleve import RecupererInformationEleve
from ecole.infrastructure.notes_repository import NotesRepository
from ecole.usecases.recuperer_notes_eleve import RecupererNotesEleve
from ecole.usecases.ajouter_note_eleve import AjouterNoteEleve
from ecole.usecases.obtention_diplome_eleve import CalculerDiplomeEleve
from ecole.infrastructure.professeur_repository import ProfesseurRepository
from ecole.infrastructure.cours_repository import CoursRepository
from ecole.usecases.lister_cours import ListerCours
from ecole.domain.entites import eleve_entite

repo_eleve = EleveRepository()
repo_notes = NotesRepository()
repo_cours = CoursRepository()
repo_prof = ProfesseurRepository()

def ajouterEleve():
    try:
        e = eleve_entite.EleveEntity(
            id=int(input("ID : ")),
            nom=input("Nom : ").strip(),
            prenom=input("Prénom : ").strip(),
            date_naissance=input("Date de naissance : ").strip(),
            email=input("Email : ").strip(),
            cours_ids=cours_ids
        )
        AjouterEleve(repo_eleve).execute(e.__dict__)
        print("Élève ajouté")
    except Exception as ex:
        print("", ex)

def RecupérerInformationEleve():
    eid = int(input("ID de l'élève : "))
    e = RecupererInformationEleve(repo_eleve).execute(eid)
    print(e if e else " Élève introuvable")

def RecupererNoteEleve():
    eid = int(input("ID de l'élève : "))
    notes = RecupererNotesEleve(repo_notes).execute(eid)
    print(notes if notes else " Pas de notes")

def ajouternote():
    eid = int(input("ID de l'élève : "))
    matiere = input("Matière : ").strip()
    note = float(input("Note : "))
    AjouterNoteEleve(repo_notes).execute(eleve_id=eid, matiere=matiere, note=note)
    print(" Note ajoutée")

def calculerDiplome():
    eid = int(input("ID de l'élève : "))
    res = CalculerDiplomeEleve(repo_notes).execute(eid)
    print(res)

def listercours():
    data = ListerCours(repo_cours, repo_prof).execute()
    for c in data["cours"]:
        print(f"{c['cours']} ({c['code']}) - Professeur : {c['professeur']}")

actions = {
    "1": ajouterEleve,
    "2": RecupérerInformationEleve,
    "3": RecupererNoteEleve,
    "4": ajouternote,
    "5": calculerDiplome,
    "6": listercours
}

while True:
    print("\n1. Ajouter élève\n2. Consulter élève\n3. Consulter notes\n4. Ajouter note\n5. Calculer diplôme\n6. Lister cours\n0. Quitter")
    choix = input("Choix : ").strip()
    if choix == "0": break
    action = actions.get(choix)
    if action:
        action()
    else:
        print(" Choix invalide")
