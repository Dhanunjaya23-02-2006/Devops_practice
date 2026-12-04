# Flask DevOps Practice App

A minimal, production-ready Flask application designed for practicing DevOps workflows (Docker, CI/CD, reverse proxies, cloud VMs, and Kubernetes).

## Endpoints

- `GET /` — Status dashboard showing environment, version, hostname, and uptime
- `GET /health` — JSON health check (`200 OK`) for Docker `HEALTHCHECK`, load balancers, and Kubernetes probes
- `GET /api/info` — JSON runtime metadata (`app_name`, `environment`, `version`, `hostname`, `uptime_seconds`, `timestamp`)

## Environment Variables

| Variable | Default | Description |
| --- | --- | --- |
| `APP_NAME` | `Flask DevOps Demo` | Application display name |
| `APP_ENV` | `development` | Deployment environment label (e.g., `staging`, `production`) |
| `APP_VERSION` | `1.0.0` | Version tag injected during builds/releases |
| `HOST` | `0.0.0.0` | Bind address when running `python app.py` |
| `PORT` | `5000` | Port to listen on |
| `FLASK_DEBUG` | `false` | Set `true` only for local debugging |

## Quick Start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run locally with Flask's built-in server:

```bash
python app.py
```

Run with Waitress (cross-platform WSGI, works on Windows & Linux):

```bash
python -m waitress --host=0.0.0.0 --port=5000 app:app
```

Run with Gunicorn (standard for Linux / Docker containers):

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

Run tests:

```bash
python -m pytest
```
