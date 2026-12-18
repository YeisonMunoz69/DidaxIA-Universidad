[Back to DidaxIA](../README.en.md) · [Español](instalacion.md) · English

# Installing the university release

This guide covers three environments. A local setup makes the website and tutor accessible only on the same computer. On a virtual private server (VPS), Caddy can handle incoming connections directly, or you can use a server where an institutional proxy already handles encrypted traffic.

The interface uses Svelte. A Python server exposes the tutor through FastAPI. PostgreSQL stores the data and uses pgvector to index course passages for retrieval. Caddy serves both the website and the app. [VERSION-ENTREGA.txt](../VERSION-ENTREGA.txt) identifies the code revision described in the thesis and the checksum for the course material manifest. The catalog lists [permissions for each work](../contenido/corpus/fuentes.json) and [page mappings](../contenido/corpus/partes.json).

## 1. Prepare the environment

Use Docker Desktop with Linux containers or [Docker Engine on 64-bit Linux](https://docs.docker.com/engine/install/ubuntu/). You will need Docker Compose 2.24.4 or later, Bash, `curl`, `jq`, `openssl`, `sha256sum` and the system archive tools. Start with 4 GB of memory and 20 GB of free disk space. Having 8 GB of memory leaves more room for building the images and loading the model.

The first installation downloads images, dependencies and the multilingual E5 model, which converts text to numerical representations to find related passages. Google sign-in and the institution’s approved generation provider also need network access.

Clone the [public repository](https://github.com/YeisonMunoz69/DidaxIA-Universidad) or unpack the release in a private directory. Run all commands at the project root, where `VERSION-ENTREGA.txt` is located. On Windows, use Git Bash. If a checksum fails, inspect the copy before continuing.

```bash
cat VERSION-ENTREGA.txt
sha256sum -c MANIFIESTO-CORPUS.sha256
docker compose version
umask 077
test -e .env || cp .env.ejemplo .env
chmod 600 .env
openssl rand -hex 32
```

The last command generates a password. In `.env`, enter the same value in `PGPASSWORD_AGENTE` and the password field of the `AGENTE_BD` connection string. A hexadecimal password avoids the need to encode special characters in the address. Keep the file out of version control and use the institution’s process for managing secrets.

## 2. Choose an environment

**Local computer.** Configure the PostgreSQL password, generation provider, Google web client, institutional domain and owner accounts in `.env`. The [local profile](../compose.local.yaml) overrides the example addresses with `http://localhost:18080` for the tutor and `http://localhost:18081` for the website. If a port is in use, change `DIDAXIA_PUERTO_APP_LOCAL` or `DIDAXIA_PUERTO_PORTADA_LOCAL` before building.

Register `http://localhost` and `http://localhost:18080` as authorized origins for the [Google web client](https://developers.google.com/identity/gsi/web/guides/get-google-api-clientid). Adjust the second origin if you change the tutor port. Open the tutor using `localhost` and an authorized institutional account.

**Dedicated or shared server.** Set up domain name system (DNS) entries for the app, the public site and its alias. Point all three to the server. On a dedicated server, ports 80 and 443 receive traffic for Caddy. PostgreSQL and the internal application interface stay on the Compose network.

## 3. Configure accounts, provider and domains

Register the exact application origin with the Google web client. Use the HTTPS address on a server. The test account must belong to the Google Workspace domain in `DOMINIO_INSTITUCIONAL`. Accounts listed in `INVESTIGADORES_PROPIETARIOS` receive the owner role at sign-in.

The example covers part of the [configuration template](../.env.ejemplo). Replace the placeholders, accounts and domains with values for your deployment. Keep the remaining variables from the template.

```dotenv
PGPASSWORD_AGENTE=CLAVE_HEXADECIMAL_GENERADA
AGENTE_BD=postgresql://agente:CLAVE_HEXADECIMAL_GENERADA@base:5432/agente
AGENTE_LLM=deepseek
DEEPSEEK_API_KEY=CLAVE_PROPIA_AUTORIZADA
GOOGLE_CLIENT_ID=CLIENTE_WEB_PROPIO.apps.googleusercontent.com
DOMINIO_INSTITUCIONAL=universidad.example
INVESTIGADORES_PROPIETARIOS=operador@universidad.example
DOCENTES_AUTORIZADOS=
INVESTIGADORES_AUTORIZADOS=
DOMINIO=app.didaxia.universidad.example
DOMINIO_PUBLICO=didaxia.universidad.example
DIDAXIA_DOMINIO_ALIAS=www.didaxia.universidad.example
ORIGEN_APLICACION=https://app.didaxia.universidad.example
ORIGEN_PUBLICO=https://didaxia.universidad.example
DIDAXIA_IP_PUBLICACION=0.0.0.0
DIDAXIA_PUERTO_HTTP=80
DIDAXIA_PUERTO_HTTPS=443
DIDAXIA_PILOTO_UNIVERSIDAD=0
CORREO_INVESTIGACION=didaxia@universidad.example
CORREO_PRIVACIDAD=privacidad@universidad.example
RESEND_API_KEY=
RESEND_REMITENTE=
```

Requests to the generation provider may include course passages. Use an authorized key and check which materials the institution allows the provider to process. To enable email, set both `RESEND_API_KEY` and `RESEND_REMITENTE` with a verified sender. Leaving both blank records notices without sending them. Assign monitored institutional inboxes for research and privacy. The [university profile](../compose.universidad.yaml) disables pilot mode by default.

**Shared VPS only.** If an existing server accepts HTTPS requests and forwards them to the app (a reverse proxy), use the [shared profile](../compose.vps-compartida.yaml). Set `DIDAXIA_DOMINIO_APP`, `DIDAXIA_DOMINIO_PUBLICO`, `DIDAXIA_DOMINIO_ALIAS` and the assigned port in `DIDAXIA_PUERTO_HTTP`. The proxy must preserve the `Host` header and forward requests to the local port that Compose publishes. Keep `ORIGEN_APLICACION` and `ORIGEN_PUBLICO` set to the HTTPS addresses used by the browser. Review [robots.txt](../frontend/publico/robots.txt) before enabling indexing. Configure any access restrictions at the server accepting connections.

## 4. Prepare the database, import materials and start services

Start a Bash session without variables exported from another deployment. Compose gives those variables precedence over `.env`. Choose **one** of the following functions and keep the same shell session for checks and maintenance.

```bash
# Local Docker
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml -f compose.local.yaml "$@"; }
```

```bash
# Dedicated VPS
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml "$@"; }
```

```bash
# Shared VPS
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml -f compose.vps-compartida.yaml "$@"; }
```

Check the configuration before starting services. Proceed to `dc up` only if `dc config` finishes without errors.

```bash
dc config --quiet
dc up -d --build --wait --wait-timeout 2400
dc ps -a
```

Compose waits for PostgreSQL and applies the schema changes from [infraestructura/esquema](../infraestructura/esquema/). It then imports the [passages](../contenido/corpus/fragmentos/) that meet the mathematical review criterion and builds the index in PostgreSQL. The import uses the packaged passages and catalog, so it does not need to extract text from the PDFs again. If the import fails, the application server cannot start.

The `migraciones`, `ingesta` and `frontend-build` jobs finish once their tasks are complete. Expect `Exited (0)` for all three. Caddy serves the interface when the build completes and the application server responds. Use these commands to inspect the logs.

```bash
dc logs --tail=80 migraciones ingesta
dc logs --tail=80 backend caddy
```

The library retains authorized materials, transcriptions and PDF sections. The system mounts concepts, their relationships and tutor templates as read-only data. Use a test owner account to check a fresh installation without importing pilot data. Complete [step 7](#7-publish-consent-materials) before enabling student use.

## 5. Check a conversation

The example uses the default local addresses. On a server, substitute the appropriate HTTPS addresses.

```bash
# Local Docker. On a VPS, use the HTTPS addresses for your installation.
APP=http://localhost:18080
PUBLICO=http://localhost:18081
curl -fsS "$APP/api/salud" | jq '{faltantes, notificacion}'
curl -sS -o /dev/null -w '%{http_code}\n' "$APP/api/sesion"       # 401 when signed out
curl -sS -o /dev/null -w '%{http_code}\n' "$PUBLICO/api/salud"    # 404
```

When signed out, the session endpoint should return `401`. The public site should return `404` for the internal health endpoint. On a VPS, also check that `/robots.txt` on the alias returns a `301` redirect to the public site. With notifications enabled, expect `faltantes: []`. If email is disabled, the health response reports it as missing. Investigate any other missing item before enabling access.

Sign in with the institutional test account. Check the assigned role and confirm that `GET /api/sesion` returns `200`. Start a conversation in Spanish and ask “¿Cómo se obtiene la derivada de x² mediante el límite del cociente incremental?” This asks how to derive x² using the limit of the difference quotient. Open the cited source and check its passage identifier against the [manifest](../MANIFIESTO-CORPUS.csv). Confirm that the entry matches the work and passage cited.

If the turn has no source, mark the check as incomplete even if the service responds. Record the code revision, manifest checksum, date, settings without secrets and response codes. Omit credentials, test email addresses and session data.

## 6. Recover or update an installation

Before updating, keep the previous release and record its Git revision. Back up PostgreSQL, restricted files and profile photos using institutional procedures. This example saves the database and checks that the archive index is readable.

```bash
umask 077
mkdir -p "$HOME/respaldos-didaxia"
DUMP="$HOME/respaldos-didaxia/agente-$(date -u +%Y%m%dT%H%M%SZ).dump"
dc exec -T base pg_dump -U agente -d agente -Fc > "$DUMP" &&
  test -s "$DUMP" &&
  dc exec -T base pg_restore --list < "$DUMP" > /dev/null
```

Test restoration in an isolated instance. Store backups outside the repository, protect `.env` and retain the volumes. Avoid `down -v`, which deletes volumes. If a service fails to start, inspect the logs, correct the cause and run `dc up` again. Users need to sign in again after an application server restart.

Before reverting to an earlier release, check that the database schema is still compatible. If a migration is incompatible, restore and verify a backup in an isolated database before changing the active instance.

## 7. Publish consent materials

A new database has no published consent materials. Use the `dc` function for the selected server and the absolute path of a private directory **outside the repository**. The container needs read access. Check `dc ps` to confirm the university instance. Replace the sample path with the approved package location and run the read-only check.

```bash
PAQUETE=/ruta/privada/al/paquete-aprobado
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones \
  python -m infraestructura.operacion.publicar_consentimiento \
  --manifiesto /textos/manifiesto.json --textos /textos --dry-run
```

Compare the checksums against the institutional approval. The following command reads the current status using the database address inside the container without displaying the password.

```bash
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones sh -ec '
  export AGENTE_BD_PUBLICACION="$AGENTE_BD"
  exec python -m infraestructura.operacion.estado_consentimiento \
    --manifiesto /textos/manifiesto.json --textos /textos'
```

**The final command writes to the database.** Run it only if the status requires publication and the texts, checksums and target instance match the institutional authorization.

```bash
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones sh -ec '
  export AGENTE_BD_PUBLICACION="$AGENTE_BD" AGENTE_PUBLICACION_AUTORIZADA=1
  exec python -m infraestructura.operacion.publicar_consentimiento \
    --manifiesto /textos/manifiesto.json --textos /textos --confirmar-publicacion'
```

[Back to DidaxIA](../README.en.md) · [Publication code](../infraestructura/operacion/publicar_consentimiento.py)
