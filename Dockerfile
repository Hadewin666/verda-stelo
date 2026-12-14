# --- Bauen: Kurs exportieren, Sprachdateien uebernehmen, Web-App bauen --------
FROM node:22-bookworm-slim AS build

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      python3 python3-venv python3-dev build-essential \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /build

# Node-Abhaengigkeiten (eigener Schritt, damit Docker sie zwischenspeichert)
COPY app/package.json app/yarn.lock ./
COPY app/apps/web/package.json apps/web/
COPY app/apps/answer-corrector/package.json apps/answer-corrector/
COPY app/apps/lluis/package.json apps/lluis/
RUN yarn install --frozen-lockfile --ignore-engines --network-timeout 600000

# Python-Werkzeuge fuer den Kurs-Export
COPY app/requirements.txt ./
RUN python3 -m venv /venv \
 && /venv/bin/pip install --no-cache-dir --prefer-binary -r requirements.txt
ENV PATH="/venv/bin:${PATH}"

# Quellcode und Kurs
COPY app/ ./
COPY kurs/ ./courses/esperanto-de/
# Fehlen nach einer Kursaenderung noch Sprachdateien, trotzdem bauen
ENV SPRACHE_FEHLT=warnen
RUN ./scripts/build.sh

# --- Ausliefern: schlanker nginx ---------------------------------------------
FROM nginx:stable-alpine
COPY nginx/default.conf.template /etc/nginx/templates/default.conf.template
COPY --from=build /build/apps/web/__sapper__/export /usr/share/nginx/html
EXPOSE 80
