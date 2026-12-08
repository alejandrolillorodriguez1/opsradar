import pytest
from app.core.security import hash_password,verify_password

def test_correct_pass():
    password = "Example password for testing"
    hash_pass = hash_password(password)

    assert hash_pass != password
    assert verify_password(password, hash_pass)

def test_incorrect_pass():
    password = "Example password for testing"
    password1 = "Secoond password for testing"

    hash_pass = hash_password(password)
    assert not verify_password(password1,hash_pass)

    