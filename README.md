# Projet Master 1 - python BP - DDD 
 
 ## Introduction 
 Ce projet est une application web en python qui permet d'appréhender le pattern DDD et les bonnes pratique de dévelepement 

 ## Installation 
Pour installer le projet, il faut d'abord installer les dépendences du projet. Pour ce faire, il suffit de lancer les commandes suivantes :

Créer un virtualenv: 

```bash
python -m venv venv
``` 

Ensuite, il faut activer le virtualenv

```bash
venv\Scripts\activate
``` 

Enfin, il faut installer les dépendences du projet : 

```bash
pip install -r requirements.txt
``` 

## Structure du projet 

## Module Ecole 

```
ecole/
│
├── __init__.py
├── domain/
│   ├── __init__.py
│   ├── entites/                
│   │   ├── __init__.py
│   │   ├── eleve_entite.py
│   │   ├── professeur_entite.py
│   │   └── cours_entite.py
│   ├── repository/
│       ├── __init__.py
│       └── eleve_repository_interface.py
│
├── infrastructure/
│   ├── __init__.py
│   ├── eleve_repository.py
│   ├── cours_repository.py
│   ├── notes_repository.py
│   ├── professeurs_repository.py
│   └── db/                     
│       ├── cours.json
│       ├── eleves.json
│       ├── notes.json
│       └── professeurs.json
│
├── usecases/
│   ├── __init__.py
│   ├── ajouter_eleve.py
│   ├── recuperer_information_eleve.py
│   ├── ajouter_note_eleve.py
│   ├── recuperer_notes_eleve.py
│   ├── obtention_diplome_eleve.py
│   └── lister_cours.py
│
├── test/
│   ├── __init__.py
│   ├── test_eleve_entite.py
│   ├── test_ajouter_eleve.py
│   ├── test_recuperer_information_eleve.py
│   ├── test_ajouter_note_eleve.py
│   ├── test_recuperer_notes_eleve.py
│   ├── test_calculer_diplome_eleve.py
│   └── test_lister_cours.py
│
├── main.py                     
├── container.py                
└── README.md
```
## Module Compte

``` compte/
│
├── domain/
│   ├── __init__.py
│   ├── entite/
│   │   ├── __init__.py
│   │   └── utilisateur_entite.py             
│   └── repository/
│       ├── __init__.py
│       └── utilisateur_repository_interface.py  
│
├── infrastructure/
│   ├── __init__.py
│   ├── utilisateur_repository.py             
│   └── db/
│       ├── __init__.py
│       └── utilisateurs.json                 
│
├── usecases/
│   ├── __init__.py
│   ├── ajouter_utilisateur.py
│   ├── authentifier_utilisateur.py
│   └── verifier_droit.py
│
├── test/
│   ├── __init__.py
│   ├── conftest.py                          
│   ├── test_ajouter_utilisateur.py
│   ├── test_utilisateur_entite.py
│   └── test_json_format.py

```

## Domain

Le domaine contient les objets métier et les interfaces de repository.  
Il représente le **cœur métier** de l’application.

Voici les principaux composants du domaine de ce projet :

Pour Ecole : 

- **EleveEntity** : représente un élève avec ses informations personnelles et les cours auxquels il est inscrit.
- **ProfEntity** : représente un professeur et la matière qu’il enseigne.
- **CoursEntity** : représente un cours et le professeur associé.
- **EleveRepositoryInterface** : définit les méthodes pour gérer les élèves (ajout, récupération) sans dépendre d’une implémentation concrète.

Pour Compte :

- **UserEntity** : représente un utilisateur avec email, mot de passe et rôle (élève, professeur, admin).

- **UtilisateurRepositoryInterface** : définit les méthodes pour gérer les utilisateurs sans dépendre d’une implémentation concrète.
---

## Infrastructure

L’infrastructure contient les implémentations concrètes pour accéder aux données, via des fichiers JSON dans ce projet.  
Elle est responsable de la **persistance des données**, mais ne contient pas de logique métier.

Voici les principaux composants de l’infrastructure :

Pour Ecole : 

- **EleveRepository** : gère la persistance des élèves (ajout et récupération) dans `eleves.json`.
- **CoursRepository** : gère la persistance des cours dans `cours.json`.
- **NotesRepository** : gère la persistance des notes des élèves dans `notes.json`.
- **ProfesseurRepository** : gère la persistance des professeurs dans `professeurs.json`.
- **db/** : dossier contenant les fichiers JSON simulant la base de données (`eleves.json`, `cours.json`, `notes.json`, `professeurs.json`).

Pour Compte : 

- **UtilisateurRepository** : gère la persistance des utilisateurs dans `utilisateurs.json`.

- **db/** : contient `utilisateurs.json` simulant la base de données des comptes.
---

## UseCases

Les use cases contiennent la logique métier et sont isolés de l’infrastructure (bases de données, fichiers JSON, etc.).  

Voici les principaux use cases de ce projet :

Pour Ecole : 

- **AjouterEleve** : ajoute un nouvel élève après avoir vérifié que l’ID n’existe pas déjà.
- **RecupererInformationEleve** : récupère les informations complètes d’un élève à partir de son ID.
- **AjouterNoteEleve** : ajoute  une note pour un élève.
- **RecupererNotesEleve** : récupère toutes les notes d’un élève.
- **CalculerDiplomeEleve** : calcule si l’élève a obtenu son diplôme en fonction de la moyenne de ses notes.
- **ListerCours** : liste tous les cours disponibles avec le nom du professeur associé.

Pour Compte : 

- **AjouterUtilisateurUseCase** : ajoute un utilisateur après avoir vérifié que l’email ou l’ID n’existent pas déjà.
- **AuthentifierUtilisateurUseCase** : vérifie la correspondance email / mot de passe.
- **VerifierDroitsUseCase** : vérifie si un utilisateur peut effectuer une action donnée

## Démarrage 

Pour exécuter les usecases de l'École, il suffit de lancer le script principal :

``` bash 
python main.py 
```
Pour exécuter les usecases du module Compte, il suffit de lancer le script principal :

``` bash 
python main2.py 
```
## Tests

Tests unitaires avec **pytest**, organisés selon le pattern **Given/When/Then**.

Les tests portent sur :

- Les **entités** : vérification des règles métier.
- Les **use cases** : vérifier le comportement de la logique métier.

Lancer les tests :

```bash
pytest -v
```
Pour générer un rapport HTML: 

```bash 
pip install pytest-html
pytest --html=rapport_tests.html -v
```

## Couverture des tests

Pour mesurer la couverture des tests avec pytest-cov, il faut installer le module :

```bash
pip install pytest-cov
``` 
Lancer les tests avec coverage pour École et Compte : 


```bash
pytest --cov=ecole --cov=compte --cov-report html -v
``` 
## Cloner le dépôt GitHub

```bash
git clone https://github.com/Jihenhadhri/DDD.git
```  
