FROM python:3.15-slim

WORKDIR /usr/src/app

# Install dependencies first so this layer is cached across source changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# See exact list of excluded files in .dockerignore
COPY . .

RUN useradd --system --no-create-home landing
USER landing

# Port 80 is what the bridgehead's Traefik routes to. Binding it as non-root relies on
# Docker setting net.ipv4.ip_unprivileged_port_start=0 in the container (default since 20.10).
EXPOSE 80

# Bypass any proxy settings injected into the container, the check only ever talks to localhost
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s \
    CMD ["python", "-c", "import urllib.request as r; r.build_opener(r.ProxyHandler({})).open('http://127.0.0.1/health', timeout=2)"]

CMD [ "gunicorn", "-b", "0.0.0.0:80", "app:create_app()" ]
