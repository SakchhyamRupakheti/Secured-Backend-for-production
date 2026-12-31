# Secure Django REST API Starter

A reusable Django REST Framework backend starter with email-based
authentication, JWT access and refresh tokens, role-based permissions,
PostgreSQL, security settings, logging, and automated tests.

This repository is intended as a **starting point** for projects such as
job portals, e-commerce platforms, learning management systems, social
applications, and SaaS products.

> **Important:** This is a reusable foundation, not a complete
> application for every use case. Keep the security and authentication
> foundation where appropriate, then add or modify models, serializers,
> views, permissions, and business rules for each project.

------------------------------------------------------------------------

## Table of contents

1.  [What this project includes](#what-this-project-includes)
2.  [Technology stack](#technology-stack)
3.  [Project structure](#project-structure)
4.  [Requirements](#requirements)
5.  [Installation from scratch](#installation-from-scratch)
6.  [Environment variables](#environment-variables)
7.  [Database setup](#database-setup)
8.  [Run the project](#run-the-project)
9.  [API endpoints](#api-endpoints)
10. [Authentication with JWT](#authentication-with-jwt)
11. [Using the code in another
    project](#using-the-code-in-another-project)
12. [Security features and important
    notes](#security-features-and-important-notes)
13. [Run automated tests](#run-automated-tests)
14. [Production preparation](#production-preparation)
15. [Git and GitHub](#git-and-github)
16. [Troubleshooting](#troubleshooting)
17. [Useful documentation](#useful-documentation)

------------------------------------------------------------------------

## What this project includes

  -----------------------------------------------------------------------
  Feature                             Purpose
  ----------------------------------- -----------------------------------
  Custom user model                   Uses email as the login identifier

  Registration API                    Creates user accounts with password
                                      validation

  Password hashing                    Uses Django's password-hashing
                                      framework, with Argon2 configured
                                      as the preferred hasher

  JWT authentication                  Issues access and refresh tokens

  Refresh token rotation              Rotates refresh tokens and
                                      blacklists old ones

  Logout endpoint                     Blacklists the submitted refresh
                                      token

  User profile                        Lets an authenticated user
                                      view/update permitted profile
                                      fields

  Role-based permissions              Demonstrates user, staff, and
                                      superuser access

  API throttling                      Adds baseline anonymous and
                                      authenticated request limits

  PostgreSQL                          Uses PostgreSQL for the application
                                      database

  Environment variables               Keeps secrets and
                                      environment-specific configuration
                                      outside source code

  CORS and CSRF configuration         Provides a starting point for
                                      frontend/backend separation

  Security settings                   Includes production-oriented Django
                                      security settings

  Logging                             Logs application events such as
                                      successful registration

  Automated tests                     Tests important authentication and
                                      permission behaviour

  Gunicorn and WhiteNoise             Prepares the project to serve the
                                      Django application and static files
                                      in deployment
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Technology stack

-   Python
-   Django
-   Django REST Framework
-   Simple JWT
-   PostgreSQL
-   `django-environ`
-   `argon2-cffi`
-   `django-cors-headers`
-   Gunicorn
-   WhiteNoise

The exact installed versions are recorded in `requirements.txt`. Install
from that file to reproduce the project's dependency versions.

------------------------------------------------------------------------

## Project structure

The project may look similar to this:

``` text
secure-backend/
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── permissions.py
│   ├── serializers.py
│   ├── tests.py
│   ├── views.py
│   └── ...
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── venv/
├── .env
├── .gitignore
├── manage.py
└── requirements.txt
```

-   `accounts/models.py`: custom user model and user manager.
-   `accounts/serializers.py`: registration and profile data validation.
-   `accounts/views.py`: API views.
-   `accounts/permissions.py`: reusable permission classes.
-   `accounts/tests.py`: automated API tests.
-   `config/settings.py`: project settings, database, REST framework,
    JWT, security, logging, and static files.
-   `config/urls.py`: API URL routes.
-   `.env`: local secrets and environment-specific values. **Do not
    commit this file.**
-   `requirements.txt`: Python dependencies.

Your exact tree may differ depending on additional files you have
created.

------------------------------------------------------------------------

## Requirements

Install the following before starting:

-   Python 3
-   `pip`
-   PostgreSQL
-   Git

On Ubuntu/Debian:

``` bash
sudo apt update
sudo apt install python3 python3-venv python3-pip postgresql postgresql-contrib libpq-dev git
```

Check installations:

``` bash
python3 --version
pip3 --version
git --version
psql --version
```

------------------------------------------------------------------------

## Installation from scratch

### 1. Clone the repository

``` bash
git clone https://github.com/SakchhyamRupakheti/Secured-Backend-for-production.git
cd Secured-Backend-for-production
```

### 2. Create a virtual environment

``` bash
python3 -m venv venv
source venv/bin/activate
```

On Windows PowerShell, activation is usually:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Create your local environment file

Create `.env` in the project root:

``` bash
nano .env
```

Use the template below and replace the example values with your own:

``` env
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True

DB_NAME=secure_backend_db
DB_USER=secure_backend_user
DB_PASSWORD=replace-with-your-local-database-password
DB_HOST=127.0.0.1
DB_PORT=5432

ALLOWED_HOSTS=localhost,127.0.0.1
```

Generate a Django secret key:

``` bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value into `SECRET_KEY` in `.env`.

Do not put quotes around values unless your value specifically requires
them. Never share your real `.env` file or commit it to Git.

------------------------------------------------------------------------

## Environment variables

  Variable          Meaning
  ----------------- ------------------------------------
  `SECRET_KEY`      Django cryptographic secret
  `DEBUG`           Enables/disables Django debug mode
  `DB_NAME`         PostgreSQL database name
  `DB_USER`         PostgreSQL database user
  `DB_PASSWORD`     PostgreSQL database password
  `DB_HOST`         Database host
  `DB_PORT`         PostgreSQL port
  `ALLOWED_HOSTS`   Comma-separated allowed hostnames

The settings module reads these values from `.env` using
`django-environ`. If you add a new environment variable, update both the
settings code and the environment configuration.

------------------------------------------------------------------------

## Database setup

Start PostgreSQL:

``` bash
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

Open the PostgreSQL shell:

``` bash
sudo -u postgres psql
```

Create a database user and database. Replace the sample password with a
strong password:

``` sql
CREATE USER secure_backend_user WITH PASSWORD 'replace-this-password';
CREATE DATABASE secure_backend_db OWNER secure_backend_user;
\q
```

Use the same database name, username, and password in your local `.env`.

If you are running Django's test suite with PostgreSQL, the database
role may need permission to create a temporary test database. For local
development only, you can grant it:

``` sql
ALTER USER secure_backend_user CREATEDB;
```

Do not give a production application database user unnecessary
database-creation privileges.

Apply migrations:

``` bash
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` creates migration files when you change models.
`migrate` applies existing migrations to the database. Do not delete or
recreate a production database to fix migration problems.

------------------------------------------------------------------------

## Run the project

Check the Django configuration:

``` bash
python manage.py check
```

Create an administrator account:

``` bash
python manage.py createsuperuser
```

Because the custom user model uses email as `USERNAME_FIELD`, Django
will ask for the configured user fields.

Start the development server:

``` bash
python manage.py runserver
```

Open:

-   API base: `http://127.0.0.1:8000/`
-   Django admin: `http://127.0.0.1:8000/admin/`

The root URL may return a 404 if no root route is configured. That does
not necessarily mean the API is broken; test one of the endpoints below.

------------------------------------------------------------------------

## API endpoints

The routes below describe the endpoints configured in this starter.
Confirm them against `config/urls.py` if you customize the project.

  ----------------------------------------------------------------------------------
  Method            Endpoint                  Authentication    Purpose
  ----------------- ------------------------- ----------------- --------------------
  `POST`            `/api/register/`          Public            Register an account

  `POST`            `/api/token/`             Public            Obtain access and
                                                                refresh JWTs

  `POST`            `/api/token/refresh/`     Refresh token     Refresh/rotate
                                                                tokens

  `POST`            `/api/logout/`            Refresh token in  Blacklist a refresh
                                              request body      token

  `GET`             `/api/dashboard/`         Authenticated     Access user
                                                                dashboard

  `GET`             `/api/staff/`             Staff             Access staff-only
                                                                endpoint

  `GET`             `/api/admin-dashboard/`   Superuser         Access
                                                                administrator-only
                                                                endpoint

  `GET`, `PUT`,     `/api/profile/`           Authenticated     View/update
  `PATCH`                                                       permitted profile
                                                                fields
  ----------------------------------------------------------------------------------

### Register a user

Request:

``` http
POST /api/register/
Content-Type: application/json
```

``` json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "Use-A-Strong-Unique-Password-123!",
  "confirm_password": "Use-A-Strong-Unique-Password-123!"
}
```

A successful registration returns a success message and basic account
details. Passwords are write-only and are not returned.

Validation errors may occur if the email already exists, the password
fails Django's password validators, or the passwords do not match.

### Obtain JWT tokens

Request:

``` http
POST /api/token/
Content-Type: application/json
```

``` json
{
  "email": "newuser@example.com",
  "password": "Use-A-Strong-Unique-Password-123!"
}
```

A successful response contains:

``` json
{
  "refresh": "<refresh-token>",
  "access": "<access-token>"
}
```

The access token is short-lived. The refresh token is used to obtain a
new access token.

### Access an authenticated endpoint

Send the access token in the HTTP Authorization header:

``` http
GET /api/dashboard/
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Using `curl` from a terminal:

``` bash
curl http://127.0.0.1:8000/api/dashboard/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

Replace `YOUR_ACCESS_TOKEN` with the access token returned by the login
endpoint. Keep tokens private. Do not paste real tokens into public
issues, screenshots, or source code.

If you receive:

``` json
{"detail": "Authentication credentials were not provided."}
```

check that you supplied the header exactly as
`Authorization: Bearer <access-token>` and that the access token has not
expired.

### Refresh tokens

Request:

``` http
POST /api/token/refresh/
Content-Type: application/json
```

``` json
{
  "refresh": "YOUR_REFRESH_TOKEN"
}
```

With refresh rotation enabled, the server returns a new access token and
a rotated refresh token. Store the new refresh token and stop using the
old one.

### Logout

Request:

``` http
POST /api/logout/
Content-Type: application/json
```

``` json
{
  "refresh": "YOUR_CURRENT_REFRESH_TOKEN"
}
```

The logout endpoint blacklists the submitted refresh token. An
already-issued access token may remain usable until its short expiry
time. This is expected behaviour for ordinary stateless JWT access
tokens.

### Profile

Use the access token:

``` bash
curl http://127.0.0.1:8000/api/profile/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

The profile serializer should expose only fields intended to be visible
or editable by the user. Keep role flags, verification state, and other
security-sensitive fields read-only or server-managed.

------------------------------------------------------------------------

## Authentication with JWT

The project uses Simple JWT with a short access-token lifetime and
refresh-token rotation.

The settings may look similar to:

``` python
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=5),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "AUTH_HEADER_TYPES": ("Bearer",),
}
```

The blacklist app must be installed:

``` python
INSTALLED_APPS = [
    # Django apps...
    "rest_framework",
    "rest_framework_simplejwt.token_blacklist",
    "accounts",
]
```

After enabling the blacklist app, apply migrations:

``` bash
python manage.py migrate
```

**Frontend storage note:** Decide carefully where your frontend stores
tokens. Browser local storage is accessible to JavaScript and can be
exposed if your site suffers an XSS vulnerability. HttpOnly secure
cookies reduce JavaScript access but require a deliberate CSRF strategy.
Do not copy a token-storage approach without understanding its
trade-offs.

------------------------------------------------------------------------

## Using the code in another project

This repository is a starter, not a package that should be copied
blindly into every application.

### Usually reusable

  -----------------------------------------------------------------------
  File/area                           Reuse guidance
  ----------------------------------- -----------------------------------
  Custom user model and manager       Reuse if email-based identity fits
                                      the project; decide on the user
                                      model before the first migration

  Registration serializer             Reuse and adapt required fields and
                                      validation

  JWT settings and routes             Reuse if JWT authentication is
                                      appropriate

  Permission classes                  Reuse or extend for your roles and
                                      ownership rules

  Environment configuration           Reuse, but create new secrets and
                                      database credentials

  Logging configuration               Reuse and adapt log
                                      destinations/retention

  Security settings                   Reuse after checking the hosting
                                      architecture and frontend origin

  Tests                               Reuse as a baseline and add tests
                                      for your own features
  -----------------------------------------------------------------------

### Usually project-specific

You will need to create or adapt:

-   Business models, such as `Job`, `Product`, `Order`, `Course`, or
    `Post`.
-   Serializers for each business model.
-   API views or viewsets.
-   URL routes.
-   Business-specific permissions.
-   Filtering, searching, pagination, and validation.
-   Tests for the new business rules.

### Example: adding a job portal

You might create a new app:

``` bash
python manage.py startapp jobs
```

Add it to `INSTALLED_APPS`, then create your own `Job` model,
serializer, views, URLs, and tests. Keep account authentication separate
from job-specific logic.

### Important custom-user warning

If you want to use this custom user model, set `AUTH_USER_MODEL` before
creating the first migrations for a new project:

``` python
AUTH_USER_MODEL = "accounts.User"
```

Changing the user model after a project has accumulated migrations and
real user data is complicated. Plan it at the beginning.

------------------------------------------------------------------------

## Security features and important notes

### Password hashing

Django stores password hashes, not plain-text passwords. This project
configures Argon2 as the preferred hasher. Never log or return
passwords.

### Registration validation

The registration serializer checks password confirmation, uses Django
password validators, normalizes email input, and rejects unexpected
fields. Always keep privileged fields such as `is_staff` and
`is_superuser` under server/admin control.

### Permissions

The starter demonstrates different access levels:

-   Authenticated user: signed-in user endpoints.
-   Staff: staff-only endpoints.
-   Superuser: administrator-only endpoints.
-   Object ownership: use object-level permission checks when a user may
    access only their own records.

A permission class only protects an endpoint when it is actually applied
and its object-level check is executed. Review each view's
`get_object()` implementation when using object permissions.

### Throttling

Example baseline:

``` python
"DEFAULT_THROTTLE_CLASSES": [
    "rest_framework.throttling.AnonRateThrottle",
    "rest_framework.throttling.UserRateThrottle",
],
"DEFAULT_THROTTLE_RATES": {
    "anon": "20/hour",
    "user": "1000/hour",
},
```

Tune limits for your application. DRF throttling is not a complete DDoS
defence or a substitute for infrastructure-level rate limiting. For
production, use a shared cache such as Redis rather than relying on
per-process local memory.

### CORS and CSRF

Only allow frontend origins that you control. Do not use wildcard CORS
origins with credentialed requests. CORS is not authentication and does
not replace permissions.

If you use cookie-based authentication, configure CSRF protection
correctly. If you use bearer tokens in the Authorization header,
understand the different CSRF and XSS trade-offs.

### SQL injection

Prefer Django ORM queries:

``` python
user = User.objects.filter(email=email).first()
```

If raw SQL is necessary, use parameterized queries:

``` python
cursor.execute(
    "SELECT * FROM accounts_user WHERE email = %s",
    [email]
)
```

Never build SQL by concatenating untrusted user input.

### Secrets and Git

Your `.gitignore` should include at least:

``` gitignore
.env
venv/
__pycache__/
*.pyc
db.sqlite3
django.log
staticfiles/
```

A `.gitignore` does not remove a secret that was already committed. If a
secret was committed or exposed, rotate it and clean the repository
history as appropriate.

------------------------------------------------------------------------

## Run automated tests

Run the account API tests:

``` bash
python manage.py test accounts
```

The starter tests cover important behaviours such as:

-   User registration.
-   Preventing registration from assigning privileged roles.
-   JWT login.
-   Requiring authentication for protected endpoints.
-   Authenticated dashboard access.
-   Profile access.
-   Blocking normal users from staff/admin endpoints.

A successful run should report that the tests passed. If PostgreSQL
reports that it cannot create a test database, check the database role's
test-database privileges for your local development environment.

Add tests whenever you add a model, endpoint, permission, or business
rule. Passing these tests does not prove the whole application is
secure.

------------------------------------------------------------------------

## Production preparation

Do not deploy with development settings.

### 1. Set production environment variables

Configure these in your hosting provider's environment-variable
settings, not in a committed file:

``` env
SECRET_KEY=your-production-secret
DEBUG=False
DB_NAME=your-production-database
DB_USER=your-production-database-user
DB_PASSWORD=your-production-database-password
DB_HOST=your-production-database-host
DB_PORT=5432
ALLOWED_HOSTS=your-api-domain.example.com
```

Use a separate production database and separate credentials. Never use
your laptop's local database credentials on a public server.

If your hosting provider supplies a database URL instead of separate
database fields, adapt your settings to parse that URL securely.

### 2. Configure production origins

Set `CORS_ALLOWED_ORIGINS` to the actual frontend origin(s), and
`CSRF_TRUSTED_ORIGINS` to the trusted HTTPS origin(s) required by your
authentication setup.

Set `ALLOWED_HOSTS` to the actual API hostnames. Do not leave production
`DEBUG=True`.

### 3. Collect static files

``` bash
python manage.py collectstatic --noinput
```

WhiteNoise is configured to serve Django static files in a simple
deployment. User-uploaded media files need a separate production storage
strategy.

### 4. Run deployment checks

``` bash
python manage.py check --deploy
```

Review and resolve warnings for your actual hosting environment. Do not
blindly enable HSTS preload or long HSTS durations before HTTPS is
working and all relevant subdomains are ready.

### 5. Run migrations

Run migrations against the production database as part of a controlled
deployment:

``` bash
python manage.py migrate
```

Back up important data before production schema changes.

### 6. Start the application with Gunicorn

A typical WSGI start command is:

``` bash
gunicorn config.wsgi:application
```

Your hosting platform may require a specific bind address, port, or
start command. Follow that platform's current deployment instructions.

### 7. Production checklist

-   [ ] `DEBUG=False`
-   [ ] Unique production `SECRET_KEY`
-   [ ] Production `ALLOWED_HOSTS` configured
-   [ ] HTTPS enabled
-   [ ] Database credentials stored as environment variables
-   [ ] Production database backups configured
-   [ ] CORS restricted to known frontend origins
-   [ ] CSRF configured for the chosen authentication method
-   [ ] Static files collected and served
-   [ ] Media uploads stored appropriately
-   [ ] Migrations applied
-   [ ] Deployment checks reviewed
-   [ ] Logging and error monitoring configured
-   [ ] No secrets or tokens committed to Git
-   [ ] Tests pass

------------------------------------------------------------------------

## Git and GitHub

Check your changes:

``` bash
git status
```

Stage and commit:

``` bash
git add .
git commit -m "Describe your changes"
```

Push to GitHub:

``` bash
git push
```

For a fresh local repository, the initial remote setup may look like:

``` bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git branch -M main
git push -u origin main
```

Do not add `.env` to Git. If Git reports that `origin` already exists,
inspect it with `git remote -v` rather than adding it again.

------------------------------------------------------------------------

## Troubleshooting

### `ModuleNotFoundError`

Activate the virtual environment and install dependencies:

``` bash
source venv/bin/activate
pip install -r requirements.txt
```

### Database connection refused

Check that PostgreSQL is running:

``` bash
sudo systemctl status postgresql
```

Check database name, username, password, host, and port in `.env`.

### `Authentication credentials were not provided`

Send a valid access token:

``` http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Do not send a refresh token to ordinary protected API endpoints.

### Access token expired

Use `/api/token/refresh/` with the current refresh token. If refresh
rotation is enabled, save the newly returned refresh token.

### `DisallowedHost`

Add the hostname you are using to `ALLOWED_HOSTS`. In production,
configure the real API hostname through environment variables.

### CORS error in the browser

Add the exact frontend origin, including scheme and port, to
`CORS_ALLOWED_ORIGINS`. Restart the development server after changing
settings. CORS errors are browser-enforced; testing the endpoint with
`curl` does not reproduce browser CORS enforcement.

### Static files missing

Check `STATIC_URL`, `STATIC_ROOT`, and the WhiteNoise middleware
position. Then run:

``` bash
python manage.py collectstatic --noinput
```

### Test database permission error

For local PostgreSQL testing, grant the development database role
permission to create a test database, then rerun the tests. Avoid
granting unnecessary privileges to a production database role.

------------------------------------------------------------------------

## Useful documentation

-   [Django documentation](https://docs.djangoproject.com/)
-   [Django REST Framework
    documentation](https://www.django-rest-framework.org/)
-   [Simple JWT
    documentation](https://django-rest-framework-simplejwt.readthedocs.io/)
-   [PostgreSQL documentation](https://www.postgresql.org/docs/)
-   [WhiteNoise documentation](https://whitenoise.readthedocs.io/)
-   [Gunicorn documentation](https://docs.gunicorn.org/)
-   [Git documentation](https://git-scm.com/doc)

------------------------------------------------------------------------

## Contributing

Suggestions, fixes, and improvements are welcome. Before submitting
changes:

1.  Create a branch for your work.
2.  Keep secrets out of commits.
3.  Add or update tests.
4.  Run the test suite.
5.  Explain what changed in your pull request.

## License

Add a license file if you want others to reuse, modify, and distribute
this project. Until a license is added, do not assume that the
repository grants permission to use the code.
