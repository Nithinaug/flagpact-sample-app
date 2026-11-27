import os

from flagpact import FlagpactClient

from app import APP_VERSION, render_welcome


def test_welcome_renders():
    os.environ.setdefault("FLAGPACT_APP_VERSION", APP_VERSION)
    text = render_welcome(FlagpactClient.from_env())
    assert text.startswith("[WELCOME] ")
