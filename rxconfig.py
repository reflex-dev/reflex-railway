"""Reflex configuration.

Deployment settings come from environment variables, so the same code runs
locally and on Railway:

- DATABASE_URL: Postgres connection string (`${{Postgres.DATABASE_URL}}` on
  Railway). Without it the app uses a local SQLite file.
- REFLEX_REDIS_URL: Redis that stores state shared by every backend worker.
"""

import os

import reflex as rx
from reflex_base.constants.installer import PackageJson


def database_url() -> str:
    """Build the SQLAlchemy URL from DATABASE_URL.

    Returns:
        The URL with the psycopg driver selected, or a local SQLite URL.
    """
    url = os.environ.get("DATABASE_URL", "")
    for scheme in ("postgres://", "postgresql://"):
        if url.startswith(scheme):
            return "postgresql+psycopg://" + url.removeprefix(scheme)
    return url or "sqlite:///reflex.db"


# Reflex re-adds its own pins after the frozen install. Keep the router
# packages aligned until Reflex ships patched defaults. The lockfile uses
# minimatch 6.2.3 because fs-routes needs makeRe, removed in minimatch 11.
if PackageJson.DEPENDENCIES["react-router"] == "8.4.0":
    PackageJson._react_router_version = "8.5.3"
    PackageJson.DEV_DEPENDENCIES["@react-router/dev"] = "8.5.3"
    PackageJson.DEV_DEPENDENCIES["@react-router/fs-routes"] = "8.5.3"
if PackageJson.DEV_DEPENDENCIES["vite"] in {"8.3.2", "8.3.5"}:
    PackageJson.DEV_DEPENDENCIES["vite"] = "8.3.7"

config = rx.Config(
    app_name="app",
    db_url=database_url(),
    plugins=[rx.plugins.RadixThemesPlugin(theme=rx.theme(accent_color="violet"))],
    disable_plugins=[rx.plugins.SitemapPlugin],
)
