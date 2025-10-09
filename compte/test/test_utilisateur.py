import pytest
from compte.domain.entite.utilisateur_entite import UserEntity

def test_hash_and_verify_password():
    user = UserEntity(id=1, prenom="Aya", nom="Hammami", email="aya@example.com")
    user.definir_mot_de_passe("1234")

    assert user.verifier_mot_de_passe("1234") is True
    assert user.verifier_mot_de_passe("0000") is False
