# Repository Guidelines

## Project Structure

- `backend/app/` contains the FastAPI application. Put endpoints in `api/routes/`, SQLModel definitions in `models.py`, database operations in `crud.py`, and Alembic revisions in `alembic/versions/`. Backend tests live in `backend/tests/`.
- `frontend/src/` contains the React and TypeScript app. TanStack Router routes live in `routes/`, shared UI in `components/`, and static assets in `frontend/public/`. Playwright specs live in `frontend/tests/`.
- Edit email sources in `packages/react-email/emails/` and run `bun run email:export` from the root to regenerate backend HTML templates.

## Development Commands

- From the root, run `docker compose up -d db mailpit` to start PostgreSQL and the development mail catcher.
- From `backend/`, run `uv sync`, then `uv run bash scripts/prestart.sh` to apply migrations and seed initial data. Start the API with `uv run fastapi dev`. The repo pins Python 3.14.
- Run `bun install` from the root to install JavaScript workspace dependencies. From `frontend/`, run `bun run dev` for Vite or `bun run build` to build the frontend served by FastAPI.
- After an API schema change, run `bash scripts/generate-client.sh` from the root to refresh `frontend/src/client/`.

## Style and Testing

Use four spaces and snake_case for Python functions and modules. Use PascalCase for React components and `useName` for hooks. Follow Ruff and mypy for Python and Biome for TypeScript. Run `uv run prek run --all-files` from the root before opening a PR.

Name backend tests `test_*.py` and run `uv run bash scripts/test.sh` from `backend/`. It runs pytest and writes coverage to `htmlcov/index.html`. Name browser specs `*.spec.ts` and run `bunx playwright test` from `frontend/` after starting the Compose stack as described in `frontend/README.md`.

## Commits and Pull Requests

Use short, descriptive commit subjects. Recent history includes `chore: added requirement`. Keep PRs focused, describe the change and verification, link related issues, and update tests when behavior changes. Start a discussion before major changes, as described in `CONTRIBUTING.md`. Keep real credentials out of tracked environment files.
