# AineNext 1.0

> A headless content management system built on **Laravel 13** + **React 19** + **Inertia.js 2**.

AineNext is an open-source, self-hostable headless CMS. You define content models in a modern React admin panel through **Projects**, **Collections**, and **Fields**, then consume that content from any frontend via the **REST API** (or the official starter templates). It ships with multilingual content, an asset library, version history, end-user authentication, outbound webhooks, AI assistance, and fine-grained role/permission management.

- **License**: MIT
- **Version**: 1.0.0

---

## Table of Contents

1. [Repository Structure](#repository-structure)
2. [Core Features](#core-features)
3. [Tech Stack](#tech-stack)
4. [Requirements](#requirements)
5. [Installation (Local Development)](#installation-local-development)
6. [Quick Start](#quick-start)
7. [Headless REST API](#headless-rest-api)
8. [End-User Authentication (Project Auth)](#end-user-authentication-project-auth)
9. [AI Features](#ai-features)
10. [Webhooks](#webhooks)
11. [Frontend Templates](#frontend-templates)
12. [Web Installer](#web-installer)
13. [Environment Variables](#environment-variables)
14. [Testing & Code Quality](#testing--code-quality)
15. [Deployment Notes](#deployment-notes)
16. [License](#license)

---

## Repository Structure

The CMS application lives **directly in the repository root** (Laravel backend + React/Inertia admin SPA); there is no nested `ainenext/` folder — every command below is run from the repository root.

| Path | Description |
|---|---|
| `app/` | Application code: AI agents and tools, HTTP controllers (Inertia + REST), models, services, jobs, middleware |
| `bootstrap/` | Framework bootstrap, middleware aliases, and route registration |
| `config/` | Application configuration, including openapi.php, project_auth.php, webhooks.php, ai.php |
| `database/` | Database migrations, seeders, and factories |
| `demo-projects/` | Example project JSON used by the demo project seeder |
| `installer/` | Laravel-native web installer (entry point `/install`) |
| `public/` | Web root (index.php, `images/` with favicon and logo, built assets) |
| `resources/` | `js/` — React 19 + TypeScript + Tailwind 4 admin SPA (Inertia pages); `views/` — Blade views (including swagger-ui) |
| `routes/` | web.php, api.php, admin.php, auth.php, frontend.php, console.php |
| `scripts/` | Developer helper scripts (localize-fonts.py for font localization) |
| `storage/` | Logs, cache, and uploaded files |
| `stubs/` | Code generation stubs |
| `tests/` | Pest feature and unit tests |
| `components.json` | shadcn/ui configuration |
| `composer.json` / `package.json` / `vite.config.ts` | Backend dependencies, frontend dependencies, Vite build configuration |
| `ainenext.sql` | Database dump |
| `api-guide.md` / `api-guide-zh-CN.md` | REST API guide (English / Chinese) |
| `README.md` / `README-zh-CN.md` | Project README (English / Chinese) |
| `LICENSE` | MIT license text |
| `AGENTS.md` | Agent/AI coding conventions for this repository |

The frontend starter templates (Next.js / Nuxt / Astro) live in a **separate GitHub repository** — see [Frontend Templates](#frontend-templates).

---

## Core Features

**Content Modeling**
- **Projects** — isolated multi-tenant content spaces; each project has its own locales, members, API tokens, and settings, and the public API can be enabled per project.
- **Collections & Fields** — define content models with a drag-and-drop field editor. Supported field types:
  `text`, `longtext`, `richtext`, `slug`, `email`, `password`, `number`, `enumeration`, `boolean`, `color`, `date`, `time`, `media`, `relation`, `json`, `group` (field groups / nested fields).
- **Multi-locale** — each project can configure multiple locales and a default locale; entries can be linked as translations of one another.

**Content Lifecycle**
- Draft / published / unpublished states; soft deletes (trash) with restore and permanent delete.
- **Versioning** — every entry keeps a version history with labels, snapshot preview, and one-click rollback (configurable per-entry version cap).
- **Translations** — cross-locale linked entries, one-click translation creation, and AI translation.
- Bulk create / update / delete, JSON import and export, entry duplication, search, and relation pickers.

**Assets**
- Central media library (grid/table views) with cropping, resizing, rotation, and metadata (alt, title, caption, description, author, copyright).
- Classic uploads to the local disk, or **presigned direct uploads / multipart uploads** on S3-compatible storage (`ASSET_DIRECT_UPLOAD=true`).

**Access Control**
- Full **user / role / permission** management in the admin panel (powered by Spatie Laravel Permission).
- Project-level **members** and API access settings.

**Headless API**
- A REST API isolated by project (via the `project-id` header), with API tokens, per-token abilities (`read` / `create` / `update` / `delete` / `admin` / `introspect`), rate limiting, and OpenAPI annotations on every endpoint.

**End-User Authentication (Project Auth)**
- OAuth-style authentication for the frontend apps you build: auth clients and authorization codes, JWT access/refresh tokens, session management, email verification, API keys (`uak_…`), and full audit logs.

**Webhooks**
- Outbound webhooks configured per project (optionally per collection), with delivery logs, retry logic, and SSRF protection (`WEBHOOK_ALLOW_INSECURE_HTTP`).

**AI**
- **Aine Assistant** — in-app AI chat that can operate your projects directly (create projects/collections/fields, manage content, navigate, search).
- In-editor AI content generation and cross-locale AI translation.
- Provider-agnostic: supports OpenAI / Anthropic / Gemini (configured under Settings → AI).

**Templates & Theming**
- Save a collection or an entire project as a **template** (JSON) and reuse it; the seeder ships with example templates.
- Branding and theme settings (app name, fonts, border radius, presets) with light/dark appearance.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | PHP 8.4+, **Laravel 13**, Laravel Sanctum, Spatie Laravel Permission, Intervention Image, swagger-php, Laravel AI |
| Frontend | **React 19**, TypeScript, **Inertia.js 2**, **Tailwind CSS 4**, Vite 6, Radix UI, Lexical/MDXEditor, Zod, react-hook-form, Recharts, Excalidraw |
| Database | SQLite (default) or MySQL |
| Queue / Cache / Session | Database driver by default (see `.env.example`) |
| Testing | Pest PHP 4 (+ PHPUnit) |
| Code Quality | Laravel Pint, ESLint 9, Prettier, `tsc --noEmit` |

---

## Requirements

- **PHP 8.4+** (with the usual Laravel extensions)
- **Composer** 2.x
- **Node.js 20+** and **npm** (required by Vite 6)
- Database: SQLite (zero-config, default) or MySQL
- Optional: AWS S3 / S3-compatible storage (for direct uploads), and provider API keys for the AI features

---

## Installation (Local Development)

### 1. Install backend and frontend dependencies

```bash
composer install
npm install
```

### 2. Configure the environment

```bash
cp .env.example .env
php artisan key:generate
```

The default `.env.example` is already set up for local development (SQLite); no database credentials are needed.

### 3. Create the database and seed it

```bash
php artisan migrate
php artisan db:seed
```

> With SQLite, `migrate` creates `database/database.sqlite` automatically; when you scaffold a new app with `composer create-project`, the Composer post-create-project script creates and migrates it too. With MySQL, configure the `DB_*` variables in `.env` first.

The seeder creates:

- A default **Super Admin** account: `admin@admin.com` / `password`
- Roles: **Super Admin**, **Project Admin**, **Content Editor**
- All permissions, plus example collection/project templates.
- **4 default demo projects** (21 collections / 52 entries in total):

| Project | Collections | Entries | Default Locale |
|---|---|---|---|
| CMS | 6 | 14 | en |
| Business Directory | 6 | 15 | en |
| Notes | 5 | 10 | zh |
| Link Directory | 4 | 13 | zh |

> Projects are identified by name and UUID, not by a slug; copy a project's UUID from its settings and send it as the `project-id` header.

> ⚠️ Be sure to change the default admin password before using this in a shared/production environment.

### 4. Build or start the frontend

Production build (one-off):

```bash
npm run build
```

Development mode (Vite hot reload):

```bash
npm run dev
```

### 5. Start the application

```bash
php artisan serve
```

Open **http://localhost:8000** in your browser and log in with `admin@admin.com` / `password`.

### One-command development

```bash
composer run dev
```

This starts `php artisan serve` + `php artisan queue:listen --tries=1` + `php artisan pail` (log tailing) + `npm run dev` together.

### Queue Worker

The application uses the database queue by default. Webhooks, AI, and image processing rely on queued jobs, so run the following when needed:

```bash
php artisan queue:listen
```

---

## Quick Start

1. **Create a project** from the dashboard (enter a name, choose the default locale).
2. **Add locales** under *Project → Settings → Localization* (e.g. `en`, `de`, `zh-CN`).
3. **Create collections** (e.g. `posts`, `products`) and **add fields** (text, rich text, media, relations, etc.).
4. **Add content** — create entries, save drafts, publish, translate.
5. **Expose the API** — under *Settings → API Access*, enable the public API and create an **API token**.
6. Consume the content from any frontend via the REST API (see the next section), or use a starter template from its separate repository (see [Frontend Templates](#frontend-templates)).

Tips: save a collection or project as a **template** to reuse its structure, or let the **Aine Assistant** build projects and content structures for you through conversation.

---

## Headless REST API

The public API lives under `/api`. The documentation endpoints are open; every resource request must carry two headers:

**API Documentation (Swagger UI / OpenAPI)**

- Interactive Swagger UI docs: `/api/docs`
- Raw OpenAPI specification (JSON): `/api/docs.json`

In the default local environment the full URLs are `http://localhost:8000/api/docs` and `http://localhost:8000/api/docs.json`; in other environments, replace the domain with your deployed address.

| Header | Value |
|---|---|
| `project-id` | The project **UUID** (visible in project settings) |
| `Authorization` | `Bearer <api-token>` (created under *Settings → API Access*) |

Example:

```bash
curl "https://cms.example.com/api/posts" \
  -H "project-id: 550e8400-e29b-41d4-a716-446655440000" \
  -H "Authorization: Bearer <api-token>"
```

**Main resource groups** (all controllers carry OpenAPI annotations):

| Group | Example endpoints |
|---|---|
| Project | `GET /api` — project information |
| Project config | `POST /api/project/locales`, `PUT /api/project/locales/default`, `DELETE /api/project/locales/{locale}` |
| Auth | `POST /api/auth/signup`, `POST /api/auth/login`, `POST /api/auth/refresh`, `POST /api/auth/logout`, `GET /api/auth/me`, `POST /api/auth/change-password`, API key management |
| Collections | `GET /api/collections`, `GET /api/collections/{collection}` (admin side: create/update/delete, reorder, field CRUD) |
| Content | `GET/POST /api/{collection}`, `GET/PUT/PATCH/DELETE /api/{collection}/{uuid}`, publish/unpublish/discard draft, translation linking, versions (`/versions`), bulk endpoints |
| Assets | `GET /api/files`, `POST /api/files`, `POST /api/files/bulk/upload`, direct/multipart uploads, `GET/DELETE /api/files/{identifier}` |
| Webhooks | `GET/POST /api/webhooks`, delivery logs |

**Abilities**: tokens carry abilities enforced by the `project.ability` middleware — `read`, `create`, `update`, `delete`, `admin`, `introspect` (used for API key self-checks).

**Rate limiting**: the API group has a default limit (`API_RATE_LIMIT_PER_MINUTE`, 300 requests/minute by default); the auth endpoints have their own separate limit.

---

## End-User Authentication (Project Auth)

Under *Project → Settings → Auth*, you can enable authentication for the **end users of the frontend apps you build** (not CMS administrators):

- Auth clients and authorization codes (OAuth-style flow)
- JWT access tokens + refresh tokens (configurable TTL)
- User sessions (list and revoke), email verification, account deactivation
- API keys (`uak_…`) for server-to-server calls
- **Audit logs** of authentication events

Related environment variables: `PROJECT_AUTH_ISSUER`, `PROJECT_AUTH_ACCESS_TOKEN_TTL_MINUTES`, `PROJECT_AUTH_REFRESH_TOKEN_TTL_DAYS`, `PROJECT_AUTH_ENABLE_PASSWORD_GRANT`.

---

## AI Features

1. **Settings → AI** — configure the API key for each provider (OpenAI, Anthropic, Gemini).
2. **Aine Assistant** — in-app AI chat that operates on data through tools: `CreateProject`, `CreateSchema`, `ManageContent`, `ManageProject`, `ManageSchema`, `NavigateTo`, `SearchProjects`.
3. **Content generation** — generate/rewrite content inside the editor.
4. **AI translation** — translate an entry into other locales in one click.

---

## Webhooks

Outbound webhooks notify your services about content changes. Configure them under *Project → Settings → Webhooks*:

- Target URL, secret, and the events to send (optionally scoped to a collection)
- Per-webhook delivery **logs** (request/response bodies, status codes) with pagination
- Retries via the queue
- SSRF protection: only HTTPS is allowed by default; `WEBHOOK_ALLOW_INSECURE_HTTP=true` relaxes this (development environments only)

---

## Frontend Templates

The starter templates are maintained outside this repository, in **[lyove/aine-next-project-frontend-template](https://github.com/lyove/aine-next-project-frontend-template)** — ready-made Next.js, Nuxt, and Astro front ends that consume the REST API, so you can start a site without building the API layer yourself.

- Pick the template that matches your framework and follow the setup steps in that repository's own README.
- Every template needs two values from your project: the **project UUID** (sent as the `project-id` header) and an **API token** (*Project → Settings → API Access*).
- Keep the token on the server. If the template renders content in the browser, fetch it through server-side code (SSR, server routes, or server components) instead of shipping the token in the bundle.

---

## Web Installer

AineNext includes a Laravel-native web installer available at the `/install` route (source in `installer/`), so a fresh copy can be installed entirely from a browser — no command line or shell access required:

1. Deploy it as a standard Laravel application with the site root pointing at `public` — this is the only supported layout.
2. Visit `https://your-domain/install` in a browser.
3. The wizard checks server requirements, writes `.env` based on `.env.example`, runs migrations and seeding, and creates the first administrator account.
4. Once installation completes, all `/install` routes are locked automatically (returning 404); the lock file is `storage/app/installed`.

Before installation is complete, `bootstrap/app.php` prepares `.env` automatically: it generates `APP_KEY` and temporarily switches the session / queue / cache drivers to `file` / `sync` / `file`, so the framework can boot even before the database tables exist. After migrations finish, the installer switches those three drivers back to `database`.

---

## Environment Variables

Key variables in `.env.example`:

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `AineNext 1.0` | Application name |
| `APP_URL` | `http://localhost` | Public base URL |
| `APP_VERSION` | `1.0.0` | Version shown in the app |
| `DB_CONNECTION` | `sqlite` | `sqlite` or `mysql` |
| `MAX_FILE_SIZE` | `2M` (`.env.example`; code fallback `100M`) | Size limit for classic uploads |
| `ASSET_DIRECT_UPLOAD` | `false` | Enable presigned direct/multipart uploads (requires an S3 disk + bucket CORS) |
| `AWS_*` | — | AWS credentials for the `s3` disk |
| `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GEMINI_API_KEY` | — | AI provider keys (Settings → AI) |
| `WEBHOOK_ALLOW_INSECURE_HTTP` | `false` | Allow non-HTTPS webhook targets (development only) |
| `WEBHOOK_LOG_RESPONSE_BODY_MAX_BYTES` | `8192` | Max size of logged webhook response bodies |
| `CONTENT_VERSIONS_PER_ENTRY` | `-1` | Version history cap per entry (`-1` = unlimited) |
| `API_RATE_LIMIT_PER_MINUTE` | `300` | Limit for the main `/api` group |
| `PROJECT_AUTH_*` | — | End-user auth settings (TTL, issuer, password grant) |
| `SESSION_DRIVER` / `CACHE_STORE` / `QUEUE_CONNECTION` | `database` | Drivers (SQLite-friendly defaults) |

---

## Testing & Code Quality

Run the test suite (Pest):

```bash
composer test          # or: php artisan test --compact
```

Run only some tests:

```bash
php artisan test --compact --filter=ProjectCreationTest
```

Code quality tools:

```bash
vendor/bin/pint --dirty     # format changed PHP files
npm run lint                # ESLint (auto-fix)
npm run format              # Prettier (resources/)
npm run types               # tsc --noEmit
```

---

## Deployment Notes

- Deploy as a standard Laravel application: `composer install --no-dev --optimize-autoloader`, `npm run build`, `php artisan migrate --force`, `php artisan config:cache` / `route:cache`, plus a long-running queue worker (required for webhooks, AI, and image processing).
- Point the site root at `public/` (standard Laravel deployment layout).
- MySQL is recommended in production; set `APP_ENV=production` and `APP_DEBUG=false`.
- API tokens must only be kept on the server — never ship them in browser bundles (see the template README).

---

## License

AineNext is released as open source under the [MIT License](LICENSE): anyone may use, copy, modify, merge, publish, distribute, sublicense, and sell this software, subject to the conditions in the full [LICENSE](LICENSE) text.

Copyright (c) 2026 Lyove
