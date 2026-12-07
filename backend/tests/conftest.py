from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app import crud
from app.core.config import settings
from app.core.db import engine, init_db
from app.core.security import verify_password
from app.main import app
from app.models import Item, User, UserUpdate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    if engine.url.database != "app_test":
        pytest.exit("Backend tests require app_test. Run bash scripts/test.sh.")
    with Session(engine) as session:
        init_db(session)
        superuser = crud.get_user_by_email(
            session=session, email=settings.FIRST_SUPERUSER
        )
        assert superuser is not None
        password = settings.FIRST_SUPERUSER_PASSWORD
        if not verify_password(password, superuser.hashed_password)[0]:
            crud.update_user(
                session=session,
                db_user=superuser,
                user_in=UserUpdate(password=password),
            )
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
