
from pathlib import Path

ROOT = Path(__file__).parent

directories = [
    "app/core",
    "app/shared",
    "app/api",
    "app/modules/clients",
    "app/modules/recipients",
    "app/modules/couriers",
    "app/modules/zones",
    "app/modules/parcels",
    "app/modules/delivery_history",
    "app/modules/authentication",
    "app/modules/chatbot",
    "migrations",
    "tests/unit",
    "tests/integration",
]

files = [
    "app/__init__.py",
    "app/main.py",
    "app/core/__init__.py",
    "app/core/config.py",
    "app/core/database.py",
    "app/core/dependencies.py",
    "app/core/exceptions.py",
    "app/core/exception_handlers.py",
    "app/core/logging.py",
    "app/shared/__init__.py",
    "app/shared/enums.py",
    "app/shared/pagination.py",
    "app/api/__init__.py",
    "app/api/router.py",
    "migrations/env.py",
    "tests/__init__.py",
    "tests/unit/__init__.py",
    "tests/integration/__init__.py",
    ".env.example",
]

module_files = [
    "__init__.py",
    "router.py",
    "schemas.py",
    "models.py",
    "repository.py",
    "service.py",
    "mapper.py",
]

modules = [
    "clients",
    "recipients",
    "couriers",
    "zones",
    "parcels",
    "delivery_history",
    "authentication",
    "chatbot",
]

for directory in directories:
    (ROOT / directory).mkdir(parents=True, exist_ok=True)

for file in files:
    path = ROOT / file
    path.touch(exist_ok=True)

for module in modules:
    for file in module_files:
        path = ROOT / "app" / "modules" / module / file
        path.touch(exist_ok=True)

print("SDMS architecture generated successfully.")
