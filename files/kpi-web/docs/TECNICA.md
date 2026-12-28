# Arquitectura

`Internet → proxy TLS → web (nginx, site/dist) → /api y /admin → api → PostgreSQL` y SMTP externo.

Astro (estable vigente) + `@astrojs/sitemap`; Node 24 LTS + Fastify, `zod`, `pg`, `argon2`, `nodemailer`, `@fastify/{rate-limit,cookie,formbody,view}`, `eta` con autoescape; PostgreSQL 17; `vitest`, Playwright con `@axe-core/playwright`, fuentes `@fontsource/roboto-condensed`, `@fontsource/roboto` y `@fontsource/roboto-mono`. Los scripts de `QA/` requieren Node 20 o más. `package.json` raíz: `"workspaces":["site","api"]`. Fijar versiones en el lockfile.

Cada solución, tecnología y módulo en `content/` lleva `visible: true|false`; solo `true` entra al menú, mapa del sitio y build. Datos de empresa en `content/empresa.json` (correo, teléfono, `whatsapp: "573234904388"`, sede).

## Base de datos `db/migrations/001_init.sql`
```sql
CREATE TABLE contacts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text NOT NULL, full_name text NOT NULL, company text NOT NULL,
  job_title text, phone text, country text NOT NULL DEFAULT 'CO',
  created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now());
CREATE UNIQUE INDEX contacts_email_uq ON contacts (lower(email));
CREATE TABLE opportunities (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  ref_num bigint GENERATED ALWAYS AS IDENTITY UNIQUE,
  contact_id uuid NOT NULL REFERENCES contacts ON DELETE CASCADE,
  interest text NOT NULL CHECK (interest IN ('polvo_negro','depositos','ili','monitoreo','cui','geometria','otro')),
  timeframe text CHECK (timeframe IN ('inmediato','3_meses','6_12_meses','explorando')),
  source text NOT NULL CHECK (source IN ('form','chat','manual')),
  stage text NOT NULL DEFAULT 'nuevo' CHECK (stage IN ('nuevo','contactado','calificado','propuesta','ganado','perdido','descartado')),
  score int NOT NULL DEFAULT 0, modules text[] NOT NULL DEFAULT '{}', message text NOT NULL, landing_path text, utm jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE interactions (id bigserial PRIMARY KEY,
  opportunity_id uuid NOT NULL REFERENCES opportunities ON DELETE CASCADE,
  kind text NOT NULL, body text NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE consents (id bigserial PRIMARY KEY,
  contact_id uuid NOT NULL REFERENCES contacts ON DELETE CASCADE,
  data boolean NOT NULL, marketing boolean NOT NULL, policy_version text NOT NULL,
  ip inet, user_agent text, created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE events (id bigserial PRIMARY KEY, anon_id uuid NOT NULL,
  contact_id uuid REFERENCES contacts ON DELETE CASCADE,
  name text NOT NULL, path text NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE INDEX events_anon_idx ON events (anon_id);
CREATE TABLE outbox (id bigserial PRIMARY KEY, kind text NOT NULL, payload jsonb NOT NULL,
  attempts int NOT NULL DEFAULT 0, next_try_at timestamptz NOT NULL DEFAULT now(),
  done_at timestamptz, last_error text);
CREATE TABLE users (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text UNIQUE NOT NULL, password_hash text NOT NULL);
CREATE TABLE sessions (token_hash text PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES users ON DELETE CASCADE, expires_at timestamptz NOT NULL);
```

## API
| Ruta | Contrato |
|---|---|
| `GET /api/health` | 200 `{ok:true}` solo si la base responde |
| `POST /api/leads` | campos del formulario (incluye `modules[]`) + `source`, `anon_id?`, `landing_path`, `utm`, `transcript?` → 201 `{ref:"KPI-000123"}`, 422 `{errors}`, 429 |
| `POST /api/events` | `{anon_id,name,path}` → 204; name: page_view, cta_click, video_play, chat_open |
| `/admin/*` | HTML; sin sesión 302 a `/admin/login` |

Validar en servidor; contacto único por `lower(email)`, sin sobrescribir con vacíos; nueva oportunidad por envío; transacción; consultas parametrizadas; honeypot lleno: 201 sin guardar; 5 envíos por IP cada 10 min. Al enviar, ligar los eventos de `anon_id` al contacto. La API aplica migraciones al arrancar (`schema_migrations`) y procesa `outbox` cada 30 s con espera creciente (aviso al equipo y acuse).

## CRM
Puntaje: inmediato 40, 3 meses 25, 6–12 meses 10; teléfono 10; correo no gratuito 20; interés distinto de otro 15; mensaje >200 caracteres 10; 60 o más, prioritario. Panel: filtros por etapa, interés y país; historial y páginas vistas; etapa; notas; alta manual (correos y WhatsApp directos se cargan a mano); CSV; eliminar contacto. Fase 2: `CrmAdapter{upsertContact,createDeal}` sobre `outbox` (en v1 `NoopAdapter`) para Zoho, HubSpot o Salesforce.

## Seguridad y datos
Cookies HttpOnly, Secure, SameSite=Strict; verificar `Origin`; límite de intentos; argon2; CSV con `'` ante `= + - @`; no registrar cuerpos en logs. Ley 1581 de 2012: autorización expresa con prueba; política con responsable, finalidades, derechos, canal, vigencia y terceros; consultas 10 días hábiles, reclamos 15, con prórrogas de ley. Analítica solo tras aceptar; sin aceptación no hay `anon_id`. La política la redacta un abogado.

## SEO
Título y descripción únicos, canónica, Open Graph, sitemap, robots sin `/admin`, JSON-LD `Organization`. Términos: limpieza de ductos Colombia, polvo negro, pigging, desparafinado, preparación ILI, corrosión bajo aislamiento. Lighthouse móvil ≥90; LCP <2,5 s.
