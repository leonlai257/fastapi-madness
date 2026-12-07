import os
import subprocess
import sys

from sqlalchemy import text
from sqlmodel import create_engine

from app.core.db import engine

TEST_DATABASE = "app_test"


def main() -> int:
    test_url = engine.url.set(database=TEST_DATABASE)
    maintenance_engine = create_engine(
        engine.url.set(database="postgres"), isolation_level="AUTOCOMMIT"
    )
    env = {
        **os.environ,
        "DATABASE_URL": test_url.render_as_string(hide_password=False),
    }
    # Hold a session lock through migration and testing so two runs cannot
    # migrate or clean up the shared test database at the same time.
    with maintenance_engine.connect() as connection:
        connection.execute(
            text("SELECT pg_advisory_lock(hashtext(:name))"),
            {"name": TEST_DATABASE},
        )
        exists = connection.scalar(
            text("SELECT 1 FROM pg_database WHERE datname = :name"),
            {"name": TEST_DATABASE},
        )
        if not exists:
            connection.execute(text("CREATE DATABASE app_test"))

        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"], env=env, check=True
        )
        return subprocess.run(
            [sys.executable, "-m", "coverage", "run", "-m", "pytest", "tests/"],
            env=env,
            check=False,
        ).returncode


if __name__ == "__main__":
    sys.exit(main())
