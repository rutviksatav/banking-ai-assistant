from backend.app.core.security import hash_password, verify_password


def test_hash_password():
    password = "Banking@123"
    hashed = hash_password(password)

    assert hashed != password
    assert hashed.startswith("$argon2id$")


def test_verify_correct_password():
    password = "Banking@123"
    hashed = hash_password(password)

    assert verify_password(password, hashed) is True


def test_verify_wrong_password():
    hashed = hash_password("Banking@123")

    assert verify_password("wrong123", hashed) is False


def test_same_password_generates_different_hashes():
    password = "Banking@123"

    assert hash_password(password) != hash_password(password)
