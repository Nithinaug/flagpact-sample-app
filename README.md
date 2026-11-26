# flagpact sample app

A tiny two-version app that reads one Flagsmith JSON flag, `welcome_message`, through the flagpact wrapper. It exists to try `flagpact import`.

- v1 (1.0.0) reads `text`
- v2 (2.0.0) reads `headline`, `cta.label`, and `subtitle` with a default

Try it from the flagpact repository:

```bash
.venv/bin/python -m flagpact import https://github.com/<your-user>/flagpact-sample-app
```

Expected: flag `welcome_message`, versions 1.0.0 and 2.0.0, and a draft flagpact.json.
