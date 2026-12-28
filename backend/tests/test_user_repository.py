from unittest.mock import MagicMock

from sqlalchemy.orm import Session

from backend.app.models.user import User
from backend.app.repositories.user import UserRepository


def test_get_user_by_id():
    session = MagicMock(spec=Session)
    user = User(id=1, email="rahul@example.com")
    session.get.return_value = user

    repository = UserRepository(session)

    assert repository.get_by_id(1) is user
    session.get.assert_called_once_with(User, 1)


def test_get_user_by_email():
    session = MagicMock(spec=Session)
    user = User(id=1, email="rahul@example.com")
    session.scalar.return_value = user

    repository = UserRepository(session)

    assert repository.get_by_email("rahul@example.com") is user
    session.scalar.assert_called_once()


def test_user_not_found():
    session = MagicMock(spec=Session)
    session.scalar.return_value = None

    repository = UserRepository(session)

    assert repository.get_by_email("unknown@example.com") is None
