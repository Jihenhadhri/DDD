from compte.infrastructure.utlisateur_repository import UtilisateurRepository
from compte.usecases.ajouter_utilisateur import AjouterUtilisateurUseCase
from compte.usecases.authentifier_utilisateur import AuthentifierUtilisateurUseCase

def main():
    repo = UtilisateurRepository()

    print("=== Gestion des utilisateurs ===")
    print("1 - Ajouter un utilisateur")
    print("2 - Authentifier un utilisateur")
    choix = input("Votre choix : ")

    if choix == "1":
        print("\n--- Création d'un utilisateur ---")
        id = int(input("ID : "))
        prenom = input("Prénom : ")
        nom = input("Nom : ")
        email = input("Email : ")
        mot_de_passe = input("Mot de passe : ")
        role = input("Rôle (admin/prof/eleve) : ")

        try:
            ajouter_usecase = AjouterUtilisateurUseCase(repo)
            user = ajouter_usecase.execute(
                id=id,
                prenom=prenom,
                nom=nom,
                email=email,
                mot_de_passe=mot_de_passe,
                role=role
            )
            print(" Utilisateur ajouté avec succès !")
        except ValueError as e:
            print(" Erreur :", e)

    elif choix == "2":
        print("\n--- Authentification ---")
        email = input("Email : ")
        mot_de_passe = input("Mot de passe : ")

        auth_usecase = AuthentifierUtilisateurUseCase(repo)
        est_authentifie = auth_usecase.execute(email, mot_de_passe)

        if est_authentifie:
            print(" Authentification réussie !")
        else:
            print(" Échec de l'authentification.")

if __name__ == "__main__":
    main()
