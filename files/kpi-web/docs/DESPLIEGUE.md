# VPS Hostinger

## 1. Auditoría (solo lectura, entregar y esperar aprobación)
```bash
cat /etc/os-release; uname -m; nproc; free -h; df -h /
docker version; docker compose version
docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}'
docker network ls; sudo ss -tlnp; sudo ufw status verbose
systemctl is-active nginx caddy apache2
```
Sugerido: 1 GB RAM y 10 GB libres. Las imágenes se construyen en el VPS (el Mac es ARM y el VPS puede no serlo). Si el VPS aloja agentes o automatizaciones, el sitio va en su propia red y ellos no acceden a su base.

## 2. `compose.yml`
```yaml
name: kpi
services:
  db:
    image: postgres:17-alpine
    restart: unless-stopped
    environment: { POSTGRES_DB: kpi, POSTGRES_USER: kpi, POSTGRES_PASSWORD: "${DB_PASSWORD}" }
    volumes: ["dbdata:/var/lib/postgresql/data"]
    healthcheck: { test: ["CMD-SHELL","pg_isready -U kpi -d kpi"], interval: 10s, retries: 10 }
  api:
    build: { context: ., dockerfile: api/Dockerfile }
    restart: unless-stopped
    env_file: .env
    depends_on: { db: { condition: service_healthy } }
  web:
    build: { context: ., dockerfile: site/Dockerfile, args: { PUBLIC_SITE_URL: "${PUBLIC_SITE_URL}" } }
    restart: unless-stopped
    depends_on: [api]
    ports: ["127.0.0.1:${WEB_PORT:-8085}:80"]
volumes: { dbdata: {} }
```

## 3. Dockerfiles
```dockerfile
# site/Dockerfile
FROM node:24-alpine AS build
WORKDIR /src
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci
COPY site site
COPY content content
ARG PUBLIC_SITE_URL
ENV PUBLIC_SITE_URL=$PUBLIC_SITE_URL
RUN npm run build -w site
FROM nginx:stable-alpine
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/site/dist /usr/share/nginx/html
```
```dockerfile
# api/Dockerfile
FROM node:24-alpine AS build
WORKDIR /src
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci
COPY api api
RUN npm run build -w api
FROM node:24-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci --omit=dev -w api
COPY --from=build /src/api/dist api/dist
COPY api/src/views api/views
COPY db/migrations db/migrations
USER node
CMD ["node","api/dist/server.js"]
```

## 4. `deploy/nginx.conf`
```nginx
server {
  listen 80;
  server_tokens off;
  root /usr/share/nginx/html;
  set_real_ip_from 172.16.0.0/12;
  real_ip_header X-Forwarded-For;
  client_max_body_size 64k;
  gzip on;
  gzip_types text/css application/javascript application/json image/svg+xml;
  add_header X-Content-Type-Options nosniff always;
  add_header Referrer-Policy strict-origin-when-cross-origin always;
  add_header Strict-Transport-Security "max-age=31536000" always;
  add_header Content-Security-Policy "default-src 'self'; img-src 'self' data: https://i.ytimg.com; frame-src https://www.youtube-nocookie.com; base-uri 'self'; form-action 'self'; frame-ancestors 'none'" always;
  location ~ ^/(api|admin)(/|$) {
    proxy_pass http://api:3000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto https;
  }
  location /_astro/ { expires 1y; }
  location / { try_files $uri $uri/ =404; }
  error_page 404 /404.html;
}
```
Astro: `build.inlineStylesheets:'never'`, `vite.build.assetsInlineLimit:0`, sin atributos `style`. API en `0.0.0.0:3000` con `trustProxy`.

## 5. `.env.example`
```
PUBLIC_SITE_URL=https://kpi-amsolutions.com
WEB_PORT=8085
DB_PASSWORD=
DATABASE_URL=postgres://kpi:CAMBIAR@db:5432/kpi
SESSION_SECRET=
SMTP_HOST=
SMTP_PORT=465
SMTP_USER=
SMTP_PASS=
MAIL_FROM=
MAIL_TEAM=comercialkpi@kpi-amsolutions.com
POLICY_VERSION=2026-01
PROXY_NETWORK=
```
La clave de `DATABASE_URL` debe ser la misma de `DB_PASSWORD` (generar con `openssl rand -hex 32`).

## 6. Publicación
| Proxy hallado | Acción |
|---|---|
| Traefik | `compose.traefik.yml`: unir `web` a la red externa y añadir etiquetas con los nombres reales |
| nginx/Apache en el host | virtual host a `127.0.0.1:8085` con `X-Forwarded-For`; certbot |
| 80 y 443 libres | `compose.caddy.yml`: `caddy:2`, volumen `/data`, `reverse_proxy web:80` |

DNS: A de `@` y `www` a la IP del VPS; `www` redirige a la raíz. El correo ya usa el dominio: anotar MX, SPF y DKIM y no alterarlos; verificar DMARC.

```bash
sudo mkdir -p /opt/kpi && sudo chown $USER /opt/kpi
git clone {{REPO}} /opt/kpi && cd /opt/kpi
cp .env.example .env && chmod 600 .env
docker compose up -d --build   # añadir -f del proxy
curl -fsS http://127.0.0.1:8085/api/health
docker compose exec api node api/dist/cli/create-user.js {{CORREO_ADMIN}}
```
Respaldo diario (`deploy/backup.sh`, cron): `docker compose exec -T db pg_dump -U kpi -Fc kpi > /var/backups/kpi/$(date +%F).dump`; 14 días y copia cifrada externa. Revertir: `git checkout <tag> && docker compose up -d --build`. Migraciones solo aditivas. Monitorear `/api/health`.
