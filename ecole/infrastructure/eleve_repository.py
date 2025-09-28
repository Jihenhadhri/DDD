import json
from dataclasses import asdict
from ecole.domain.entites.eleve_entite import EleveEntity
from ecole.domain.repository.eleve_repository_interface import EleveRepositoryInterface
from ecole.infrastructure.db.eleves_data import ELEVES
import os
#class EleveRepository(EleveRepositoryInterface):
    #def recuperer_eleve_par_id(self, id: int) -> EleveEntity:
      # Accept both dicts and EleveEntity instances in ELEVES
      #for e in ELEVES:
        #if isinstance(e, EleveEntity) and e.id == id:
          #return e
        #if isinstance(e, dict) and e.get("id") == id:
          #return EleveEntity(**e)
      #raise ValueError(f"Élève introuvable pour id={id}")



class EleveRepository(EleveRepositoryInterface):

    def recuperer_eleve_par_id(self, id: int) -> dict | None:
        file_path = os.path.join(os.path.dirname(__file__), "db", "eleves.json")
        list_eleves = self._charger_fichier_json(file_path)
        eleves = list(filter(lambda x: int(x["id"]) == int(id), list_eleves))
        if not eleves:
            return None
        return eleves[0]

    def ajouter_eleve(self, eleve: dict) -> None:
        """Ajoute un élève en mémoire ET dans le fichier JSON"""
        file_path = os.path.join(os.path.dirname(__file__), "db", "eleves.json")
        eleves = self._charger_fichier_json(file_path)

        # Vérifier doublon
        if any(int(e["id"]) == int(eleve["id"]) for e in eleves):
            raise ValueError(f"Un élève avec l'ID {eleve['id']} existe déjà.")

        # Ajouter
        eleves.append(eleve)

        # Écriture JSON
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(eleves, f, indent=4, ensure_ascii=False)

        # Mise à jour mémoire
        ELEVES.append(eleve)

    @staticmethod
    def _charger_fichier_json(file_path: str) -> list:
        """Lit le JSON et retourne une liste, [] si fichier inexistant"""
        if not os.path.exists(file_path):
            return []
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
