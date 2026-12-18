[Volver a DidaxIA](../README.md) · Español · [English](installation.md)

# Instalación de la entrega universitaria

Esta guía cubre tres entornos. En un equipo local, la portada y el tutor solo se abren desde el mismo equipo. En un servidor virtual privado (VPS), se puede dejar que Caddy reciba las conexiones o compartir el servidor con un intermediario institucional que ya se encargue del tráfico cifrado.

La interfaz utiliza Svelte. El servidor en Python expone las funciones del tutor con FastAPI. PostgreSQL guarda los datos y, mediante pgvector, el índice de búsqueda de pasajes. Caddy sirve la portada y la aplicación. El archivo [VERSION-ENTREGA.txt](../VERSION-ENTREGA.txt) identifica el código descrito en la monografía y la huella digital del manifiesto de materiales. El catálogo registra los [permisos por obra](../contenido/corpus/fuentes.json) y la [correspondencia de páginas](../contenido/corpus/partes.json).

## 1. Preparar el entorno

Use Docker Desktop con contenedores Linux o una [instalación de Docker Engine en Linux](https://docs.docker.com/engine/install/ubuntu/) de 64 bits. Se requiere Docker Compose 2.24.4 o posterior, Bash, `curl`, `jq`, `openssl`, `sha256sum` y las herramientas de extracción del sistema. Reserve como punto de partida 4 GB de memoria y 20 GB de disco libres. Con 8 GB de memoria hay más margen para construir las imágenes y cargar el modelo.

La primera instalación descarga imágenes, dependencias y el modelo multilingüe E5, que convierte el texto en representaciones numéricas para buscar fragmentos relacionados. Se necesita conexión también para el inicio de sesión de Google y el proveedor de generación autorizado por la institución.

Clone el [repositorio público](https://github.com/YeisonMunoz69/DidaxIA-Universidad) o descomprima la entrega en una carpeta privada. Ejecute todos los comandos desde la raíz del proyecto, donde está `VERSION-ENTREGA.txt`. En Windows, use Git Bash. Si falla la comprobación de integridad, revise la copia antes de continuar.

```bash
cat VERSION-ENTREGA.txt
sha256sum -c MANIFIESTO-CORPUS.sha256
docker compose version
umask 077
test -e .env || cp .env.ejemplo .env
chmod 600 .env
openssl rand -hex 32
```

El último comando genera una contraseña. En el archivo `.env`, use el mismo valor en `PGPASSWORD_AGENTE` y en la contraseña de la dirección `AGENTE_BD`. Una contraseña hexadecimal evita tener que codificar caracteres especiales en la dirección. Mantenga este archivo fuera del control de versiones y gestione los secretos por el canal de la institución.

## 2. Elegir dónde se ejecutará

**Equipo local.** Configure en `.env` la contraseña de PostgreSQL, el proveedor de generación, el cliente web de Google, el dominio institucional y las cuentas propietarias. El [perfil local](../compose.local.yaml) sustituye las direcciones de ejemplo por `http://localhost:18080` para el tutor y `http://localhost:18081` para la portada. Si alguno de esos puertos está en uso, cambie `DIDAXIA_PUERTO_APP_LOCAL` o `DIDAXIA_PUERTO_PORTADA_LOCAL` antes de construir las imágenes.

Registre `http://localhost` y `http://localhost:18080` como orígenes autorizados del [cliente web de Google](https://developers.google.com/identity/gsi/web/guides/get-google-api-clientid). Ajuste el segundo origen si cambia el puerto del tutor. Abra el tutor con `localhost` y una cuenta institucional autorizada.

**Servidor dedicado o compartido.** Defina los nombres de la aplicación, la portada y el alias de la portada en el sistema de nombres de dominio (DNS). Los tres deben apuntar al servidor. En un servidor dedicado, los puertos 80 y 443 reciben el tráfico de Caddy. PostgreSQL y la interfaz interna del servidor permanecen en la red de Compose.

## 3. Configurar las cuentas, el proveedor y los dominios

Registre el origen exacto de la aplicación en el cliente web de Google. En un servidor, use la dirección HTTPS. La cuenta de prueba debe pertenecer al dominio de Google Workspace que figura en `DOMINIO_INSTITUCIONAL`. Al iniciar sesión, las cuentas de `INVESTIGADORES_PROPIETARIOS` reciben el rol de propietario.

El siguiente ejemplo desarrolla parte de [la plantilla](../.env.ejemplo). Reemplace los marcadores, las cuentas y los dominios con los valores de su instalación. Conserve las demás variables de la plantilla.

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

Las consultas al proveedor de generación pueden incluir pasajes del curso. Use una clave autorizada y confirme con la institución qué materiales se pueden procesar. Para activar los avisos, configure juntos `RESEND_API_KEY` y `RESEND_REMITENTE` con un remitente verificado. Si ambos quedan vacíos, los avisos se registran sin enviarse. Asigne buzones atendidos a investigación y privacidad. El [perfil universitario](../compose.universidad.yaml) deja desactivado el modo piloto de forma predeterminada.

**Solo en una VPS compartida.** Si ya existe un servidor que recibe las conexiones HTTPS y las reenvía a la aplicación (proxy inverso), use el [perfil compartido](../compose.vps-compartida.yaml). Defina `DIDAXIA_DOMINIO_APP`, `DIDAXIA_DOMINIO_PUBLICO`, `DIDAXIA_DOMINIO_ALIAS` y el puerto asignado en `DIDAXIA_PUERTO_HTTP`. El proxy debe conservar el encabezado `Host` y reenviar las solicitudes al puerto local publicado por Compose. Mantenga `ORIGEN_APLICACION` y `ORIGEN_PUBLICO` como direcciones HTTPS del navegador. Revise [robots.txt](../frontend/publico/robots.txt) si se va a indexar la portada. El acceso restringido se configura en el servidor que recibe las conexiones.

## 4. Crear las tablas, cargar los materiales e iniciar los servicios

Abra una sesión de Bash sin variables exportadas de otra instalación. Compose da prioridad a esas variables sobre el archivo `.env`. Elija **una sola función** de las tres siguientes y conserve la misma sesión para las comprobaciones y el mantenimiento.

```bash
# Docker local
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml -f compose.local.yaml "$@"; }
```

```bash
# VPS dedicada
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml "$@"; }
```

```bash
# VPS compartida
dc() { docker compose --env-file .env -f compose.produccion.yaml -f compose.universidad.yaml -f compose.vps-compartida.yaml "$@"; }
```

Compruebe la configuración antes de iniciar los servicios. Continúe con `dc up` solo si `dc config` termina sin errores.

```bash
dc config --quiet
dc up -d --build --wait --wait-timeout 2400
dc ps -a
```

Compose espera a que PostgreSQL responda y aplica los cambios de esquema de [infraestructura/esquema](../infraestructura/esquema/). A continuación, carga los [fragmentos](../contenido/corpus/fragmentos/) que cumplen el criterio de revisión matemática y construye el índice en PostgreSQL. El proceso usa los fragmentos y el catálogo incluidos en la entrega. No necesita volver a extraer texto de los PDF. Si la carga falla, el servidor de la aplicación queda a la espera.

Los procesos `migraciones`, `ingesta` y `frontend-build` terminan una vez cumplida su tarea. Para los tres, el estado esperado es `Exited (0)`. Caddy sirve la interfaz cuando la compilación termina y el servidor responde. Consulte los registros con estos comandos.

```bash
dc logs --tail=80 migraciones ingesta
dc logs --tail=80 backend caddy
```

La biblioteca conserva los materiales autorizados, las transcripciones y las secciones en PDF. Los conceptos, las relaciones entre ellos y las plantillas del tutor se montan en modo de solo lectura. En una base nueva se puede verificar la instalación con una cuenta propietaria de prueba sin copiar información del piloto. Antes de habilitar el uso con estudiantes, complete el [paso 7](#7-publicar-los-textos-de-consentimiento).

## 5. Comprobar una conversación

Las direcciones del ejemplo corresponden al perfil local. En un servidor, sustitúyalas por las direcciones HTTPS correspondientes.

```bash
# Docker local. En VPS use las direcciones HTTPS de su instalación.
APP=http://localhost:18080
PUBLICO=http://localhost:18081
curl -fsS "$APP/api/salud" | jq '{faltantes, notificacion}'
curl -sS -o /dev/null -w '%{http_code}\n' "$APP/api/sesion"       # 401 sin sesión
curl -sS -o /dev/null -w '%{http_code}\n' "$PUBLICO/api/salud"    # 404
```

Sin sesión, la consulta al estado de la cuenta debe devolver `401`. La portada pública debe devolver `404` en la ruta interna de salud. En una VPS, compruebe además que `/robots.txt` en el alias redirige a la portada con el código `301`. Con los avisos activos se espera `faltantes: []`. Si el correo sigue desactivado, la respuesta de salud informa esa ausencia. Revise cualquier otro elemento pendiente antes de habilitar el uso.

Inicie sesión con la cuenta institucional de prueba. Confirme el rol y compruebe que `GET /api/sesion` devuelve `200`. En una conversación nueva, pregunte «¿Cómo se obtiene la derivada de x² mediante el límite del cociente incremental?». Abra la fuente y compruebe que el identificador del fragmento figura en el [manifiesto](../MANIFIESTO-CORPUS.csv) y que la ficha corresponde a la obra y al pasaje citados.

Si el turno carece de fuente, registre la prueba como incompleta aunque el servicio responda. Anote la versión del código, la huella del manifiesto, la fecha, la configuración sin secretos y los códigos de respuesta. Excluya credenciales, correos de prueba y datos de sesión.

## 6. Recuperar o actualizar una instalación

Antes de actualizar, conserve la versión anterior y su identificador de Git. Respalde PostgreSQL, los archivos privados bajo custodia y las fotos de perfil según el procedimiento institucional. Este ejemplo guarda la base y comprueba que se pueda leer el índice de la copia.

```bash
umask 077
mkdir -p "$HOME/respaldos-didaxia"
DUMP="$HOME/respaldos-didaxia/agente-$(date -u +%Y%m%dT%H%M%SZ).dump"
dc exec -T base pg_dump -U agente -d agente -Fc > "$DUMP" &&
  test -s "$DUMP" &&
  dc exec -T base pg_restore --list < "$DUMP" > /dev/null
```

Ensaye la restauración en una instancia aislada. Mantenga los respaldos fuera del repositorio, proteja `.env` y conserve los volúmenes. Evite `down -v`, que elimina los volúmenes. Si un servicio falla, revise los registros, corrija la causa y vuelva a ejecutar `dc up`. Tras reiniciar el servidor de la aplicación, se debe iniciar sesión de nuevo.

Antes de volver al código anterior, confirme que el esquema de datos sigue siendo compatible. Si la migración es incompatible, restaure y verifique un respaldo en una base aislada antes de intervenir la instancia activa.

## 7. Publicar los textos de consentimiento

Una base nueva no incluye consentimientos publicados. Use la función `dc` del servidor elegido y la ruta absoluta de una carpeta privada **fuera del repositorio**. El contenedor necesita permiso de lectura. Verifique con `dc ps` que trabaja en la instancia universitaria. Sustituya la ruta por la del paquete aprobado y ejecute la revisión sin escritura.

```bash
PAQUETE=/ruta/privada/al/paquete-aprobado
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones \
  python -m infraestructura.operacion.publicar_consentimiento \
  --manifiesto /textos/manifiesto.json --textos /textos --dry-run
```

Compare las huellas digitales con la aprobación institucional. El siguiente comando consulta el estado y toma la dirección de la base dentro del contenedor, sin mostrar la contraseña.

```bash
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones sh -ec '
  export AGENTE_BD_PUBLICACION="$AGENTE_BD"
  exec python -m infraestructura.operacion.estado_consentimiento \
    --manifiesto /textos/manifiesto.json --textos /textos'
```

**El último comando escribe en la base.** Ejecútelo únicamente si el estado consultado requiere la publicación y los textos, las huellas y la instancia coinciden con la autorización institucional.

```bash
dc run --rm --no-deps -T -v "$PAQUETE:/textos:ro" migraciones sh -ec '
  export AGENTE_BD_PUBLICACION="$AGENTE_BD" AGENTE_PUBLICACION_AUTORIZADA=1
  exec python -m infraestructura.operacion.publicar_consentimiento \
    --manifiesto /textos/manifiesto.json --textos /textos --confirmar-publicacion'
```

[Volver a DidaxIA](../README.md) · [Código de publicación](../infraestructura/operacion/publicar_consentimiento.py)
