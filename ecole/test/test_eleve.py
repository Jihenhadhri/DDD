# structuration dest tests: pattern Given/When/Then
import pytest
from dataclasses import asdict
from ecole.domain.entites.eleve_entite import EleveEntity


class TestsEntiteEleve:
    bonne_entite = {
        "id": 1,
        "nom": "Jean",
        "prenom": "Dupont",
        "date_naissance": "1990-01-01",
        "email": "jean.dupont@gmail.com",
        "cours_ids": [1, 2]
    }
    mauvaise_entite = {
        "id": 1,
        "prenom": "Dupont",
        "date_naissance": "1990-01-01",
        "email": "jean.dupont@gmail.com",
        "cours_ids": [1, 2]
    }

    def test_bonne_construction_entiere_entite(self):
        # given
        bonne_entite = self.bonne_entite
        # when
        eleve = EleveEntity(**bonne_entite)
        clefs_entite = asdict(eleve).keys()
        clefs_attendus = ['id', 'nom', 'prenom', 'date_naissance', 'email', 'cours_ids']
        # then
        assert isinstance(eleve, EleveEntity)
        for clef in clefs_entite:
            assert clef in clefs_attendus
            if clef == 'cours_ids':
                for id_cours in bonne_entite[clef]:
                    assert isinstance(id_cours, int)
        assert len(clefs_attendus) == len(clefs_entite)

    def test_mauvaise_entite_clef_obligatoire_manquante(self):
        # given
        mauvaise_entite = self.mauvaise_entite
        # when/the 
        with pytest.raises(TypeError):
            eleve = EleveEntity(**mauvaise_entite)

    def test_cours_bien_ajouter_a_eleve(self):
        # given
        eleve = EleveEntity(**self.bonne_entite)
        cours_id = 3
        liste_ancien_cours = eleve.cours_ids.copy()
        # when
        eleve.ajouter_cours_a_eleve(cours_id)
        # then
        liste_nouveau_cours = eleve.cours_ids
        unique_nouveau_cours = set(liste_nouveau_cours)
        assert isinstance(cours_id, int)
        assert cours_id not in liste_ancien_cours
        assert cours_id in liste_nouveau_cours
        for ancien_cours in liste_ancien_cours:
            assert ancien_cours in liste_nouveau_cours
        assert len(liste_nouveau_cours) == len(unique_nouveau_cours)
        assert isinstance(eleve.cours_ids, list)

