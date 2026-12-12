import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load only this copy's ignored local environment; never import the original settings.
_demo_env = BASE_DIR / '.env'
if _demo_env.is_file():
    for _line in _demo_env.read_text(encoding='utf8').splitlines():
        if '=' in _line and not _line.startswith('#'):
            _key, _value = _line.split('=', 1)
            if _key in {'DJANGO_SECRET_KEY', 'POSTGRES_PASSWORD'}:
                os.environ.setdefault(_key, _value)


SECRET_KEY = os.environ['DJANGO_SECRET_KEY']

DEBUG = True  # Demostración exclusivamente local.

ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'testserver']

INSTALLED_APPS = [
    "home",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "SECPLA",
    "auth_perfil",
    "incidencia",
    "direccion",
    "departamento",
    "encuesta",
    "territorial",
    "pregunta",
    "cuadrilla",
    "solicitud",
    "tipo_incidencia",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "proyecto_web.portfolio_access.PortfolioAccessMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "proyecto_web.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "proyecto_web.wsgi.application"

DATABASES = {'default': {
    'ENGINE': 'django.db.backends.postgresql',
    'NAME': 'incidencias_portfolio',
    'USER': 'incidencias_portfolio',
    'PASSWORD': os.environ['POSTGRES_PASSWORD'],
    'HOST': '127.0.0.1',
    'PORT': '55432',
}}

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

LANGUAGE_CODE = "es"

TIME_ZONE = "Chile/Continental"

USE_I18N = True

USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]


DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGIN_URL = '/login/'

LOGIN_REDIRECT_URL = '/'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / '.local' / 'media'

SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"
