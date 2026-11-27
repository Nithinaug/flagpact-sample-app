from flagpact import FlagpactClient

APP_VERSION = "1.0.0"


def render_welcome(client: FlagpactClient) -> str:
    cfg = client.config("welcome_message")
    return f"[WELCOME] {cfg['text']}"
