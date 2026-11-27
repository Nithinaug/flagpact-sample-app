from flagpact import FlagpactClient

APP_VERSION = "2.0.0"


def render_welcome(client: FlagpactClient) -> str:
    cfg = client.config("welcome_message")
    subtitle = cfg.get("subtitle", "")
    return f"[WELCOME] {cfg['headline']} | {subtitle} [{cfg['cta']['label']}]"
