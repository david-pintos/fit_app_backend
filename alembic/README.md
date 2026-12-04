# Alembic migration tool

This project uses [Alembic](https://alembic.sqlalchemy.org/en/latest/) as the migration tool. It helps to generate
new tables or fields on specific database tables.

The migration changes are stored on [alembic/versions](/alembic/versions) folder as python scripts.

## Useful commands

The following commands are the most common and useful commands with Alembic, all of them may be executed with `uv` in order to execute them
on a virtual environment:

| **Command** | **Function** |
| ----------- | ------------ |
| alembic init alembic | Initialize Alembic on the folder _alembic_ |
| alembic revision --autogenerate -m "..." | Generate a new migration and store it on _versions_ folder |
| alembic upgrade head | Apply all pending migrations |
| alembic downgrade -1 | Revert an applied migration |
| alembic current | Get current version |
| alembic history | Get migrations history |
| alembic check | Check unapplied migration changes |
