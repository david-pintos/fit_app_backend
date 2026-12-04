# Fit App Backend

A generic REST API backend for fitness class and event management applications, built with FastAPI.

The project provides a starting point for developing customizable backend services that can be adapted to different organizations and deployment environments.

It is designed to be reusable and extensible, keeping application-specific configuration and business logic separate from the core implementation.

> **Project status:** Early development. The API, architecture and features are subject to change. This project is not yet intended for production use.

## Features

Current functionality includes:

- REST API development using FastAPI.
- Configuration management with Pydantic Settings.
- PostgreSQL database implementation with SQLModel and SQLAlchemy
- Database migration scripts based on Alembic
- Authentication based on JSON Web Tokens (JWT).
- Password hashing and verification using pwdlib.
- Dependency-based authentication and user validation.

Additional functionality and improvements will be introduced progressively.

## Requirements

Python dependencies are declared on [pyproject.toml](/pyproject.toml) and manager through `uv`.

- Python 3.14 or later.
- FastAPI
- uv package and project management


## Getting Started


1. **Clone the repository:**

```bash
git clone https://github.com/david-pintos/fit_app_backend.git
cd fit_app_backend/
```

2. **Create the virtual environment and install dependencies:**

```bash
uv venv .venv
uv sync
```

3. **Configure environment variables:**

This project requires an environment configuration file (settings.env) which will contain all the configuration parameters, this
configuration file will be described on the next section. Once configured, it can be run with `uv` tool with the following command:

```bash
uv run fastapi dev
```

4. **Run the development server:**

Access the API on [127.0.0.1:8000](http://127.0.0.1:8000) or [127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).


## Configuration

On the previous section the configuration file has been introduced. It is consumed by the application with [pydantic-settings](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/).
This generates an object with all configuration files, which are described on [config.py](/app/config.py):

This options must be defined on an environment script named `settings.env`, the file [settings.env.sample](/settings.env.sample) shows a configuration example file.

### Authentication parameters

| **Variable** | **Description** |
| ------------ | --------------- |
| SECRET_KEY | Secret key used to sign and verify JWT tokens. Generate a secure random value using `openssl rand -hex 32`. |
| HASH_ALGORITHM | JWT signing algorithm. The default configuration uses HS256. |
| ACCESS_TOKEN_EXPIRE_DAYS | Access token validity period, expressed in days. |
| DATABASE_USER | User for database connection. |
| DATABASE_PASS | Database password for the given user. |
| DATABASE_HOST | Database URL or host. |
| DATABASE_PORT | Database connection port. |
| DATABASE_DB | Name of the PostgreSQL database to connect. |
| ADMIN_USERNAME | Administrator's username. It's created on first boot of the API. |
| ADMIN_FULLNAME | Administrator's fullname. |
| ADMIN_HASHED_PASSWORD | Administrator's password hashed with argon2 algorithm. |

Example:

```
SECRET_KEY="test-key-example"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_DAYS=15

DATABASE_USER=test
DATABASE_PASS=test1234
DATABASE_HOST=127.0.0.1
DATABASE_DB=fitappdb

ADMIN_USERNAME=admin
ADMIN_FULLNAME=admin
ADMIN_HASHED_PASSWORD=$argon2id$v=19$m=65536,t=3,p=4$WIq6s5MFnGNgKu/Jz/Qw0w$d7j/efZCPVFszjcF0KzJ0u4vRhUnJzU5DNQ+OMSWwvk
```

**Security considerations:**

- Use a unique, randomly generated secret key for each environment.
- Never commit real secrets or credentials to the repository.
- Do not reuse development secrets in production.
- Use HTTPS when deploying the API.
- Review authentication and authorization settings before exposing the service publicly.

## Database migrations

All changes on the database models are managed by [Alembic](https://alembic.sqlalchemy.org/en/latest/) tool. This tool is documented on its own README file [here](/alembic/README.md)


## Project Structure

The project follows a modular service-oriented structure. Each application module groups the components associated with a specific domain or feature.

A simplified representation of the current structure is shown below:

```
fit_app_backend/
|---- pyproject.toml
|---- settings.env
|---- alembic.ini
|---- alembic/
      |---- versions/
      |---- env.py
|---- app/
      |---- main.py
      |---- config.py
      |---- database/
      |     |---- connection.py
      |     |---- init_db.py
      |     |---- models.py
      |---- security/
      |     |---- authentication.py
      |     |---- models.py
      |     |---- routes.py
      |---- users/
            |---- models.py
```

Each module can contain its own:

- Data models.
- Request and response schemas.
- API routes and endpoints.
- Business logic and services.

Modules exposing API endpoints must be registered in the main application through FastAPI routers (_APIRoute_).

The project structure may evolve as additional features and architectural components are introduced.

## License

This project is licensed under the **GNU General Public License v3.0**. See LICENSE file for details.
