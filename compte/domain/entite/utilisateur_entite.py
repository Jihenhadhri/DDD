from dataclasses import dataclass , field
import hashlib

@dataclass
class UserEntity:
    id: int
    prenom: str
    nom: str
    email: str
    mdp_hash: str = ""
    role: str = field(default="eleve") 

    def definir_mot_de_passe(self, mot_de_passe: str):
        self.mdp_hash = hashlib.sha256(mot_de_passe.encode()).hexdigest()

    def verifier_mot_de_passe(self, mot_de_passe: str) -> bool:
        return self.mdp_hash == hashlib.sha256(mot_de_passe.encode()).hexdigest()
