# MCP Certificate (Curso Guiado)

Repositorio de una clase guiada sobre Model Context Protocol (MCP). Incluye cuadernos por capítulos, ejemplos prácticos y material de referencia para aprender a:

- Entender qué es MCP y sus implicaciones de seguridad.
- Inspeccionar y configurar MCPs de terceros (STDIO y HTTP).
- Integrar MCPs en herramientas como Gemini CLI y Windsurf.
- Crear tu propio servidor MCP con FastMCP, incluyendo generación desde un OpenAPI y pruebas locales.

## Prerrequisitos

- Herramientas a instalar:
  - UV (gestor/runner de Python): sigue la guía oficial en https://docs.astral.sh/uv/getting-started/installation/#installation-methods
  - Git: descarga en https://git-scm.com/download/win y verifica con `git --version`
  - Windsurf Editor: descarga en https://windsurf.com/download
  - Node.js: descarga LTS desde https://nodejs.org/ (marca “Add to PATH” en la instalación)
  - Docker Desktop (opcional, para MCPs en contenedor): https://www.docker.com/products/docker-desktop — verifica con `docker --version`

- Pasos iniciales del proyecto:
  1. Clona el repositorio y entra en la carpeta
     ```bash
     git clone https://github.com/SergiFuster/MCP-certificate.git
     cd MCP-certificate
     ```
  2. Crea el entorno y sincroniza dependencias con UV
     ```bash
     uv venv
     uv sync
     ```
  3. Abre la carpeta con Windsurf (`windsurf .`) y empieza el curso desde `Chapter1/`.

## Índice

- **[Prerrequisitos](#prerrequisitos)**
- **[Qué son los MCP — Chapter1/](#qué-son-los-mcp--chapter1)**
- **[Casos de uso — Chapter2/](#casos-de-uso--chapter2)**
- **[FastMCP: crea tu servidor MCP — Chapter3/](#fastmcp-crea-tu-servidor-mcp--chapter3)**
- **[Cómo ejecutar los ejemplos](#cómo-ejecutar-los-ejemplos)**
- **[Estructura del repositorio](#estructura-del-repositorio)**
- **[Referencias](#referencias)**

---

## Qué son los MCP — `Chapter1/`

Contenido en `Chapter1/chapter_1.ipynb`.

- **Conceptos:** introducción a MCP y su rol como puente entre LLMs y herramientas/servicios.
- **Seguridad:** MCP abre la puerta a prompt injection si no se gestiona bien. Recomendaciones:
  - Usar implementaciones oficiales.
  - Probar MCPs y auditar respuestas.
  - Usar claves con permisos/alcance mínimos.
  - Trabajar con cuentas/repositorios con información limitada.
- **Cómo inspeccionar MCPs:**
  - Uso de MCP Inspector (`npx -y @modelcontextprotocol/inspector`).
  - Diferencias entre **MCP tipo STDIO** (se ejecutan como procesos locales con `command`/`args`/`env`) y **MCP tipo HTTP** (servidor accesible por red con SSE/headers).

---

## Casos de uso — `Chapter2/`

Contenido en `Chapter2/chapter_2.ipynb`.

- **Gemini CLI:** instalación y uso de MCPs desde la CLI de Google Gemini.
  - Ejemplos de configuración para MCPs de terceros como Obsidian y Brave Search.
- **Obsidian MCP:** configuración vía `uvx mcp-obsidian` y variables de entorno (API Key, host/puerto).
- **Brave Search MCP:** configuración vía `npx @brave/brave-search-mcp-server` con `BRAVE_API_KEY`.
- **Windsurf:** instalación y configuración de MCPs dentro del chat de Cascade.
  - **Context7:** servidor HTTP con `serverUrl` y header `CONTEXT7_API_KEY`.
  - **TaskMaster AI:** servidor STDIO via `npx task-master-ai` con múltiples API Keys soportadas; selección de modelo y uso en el chat.

---

## FastMCP: crea tu servidor MCP — `Chapter3/`

Contenido en `Chapter3/chapter_3.ipynb` y ejemplos en `Chapter3/src/`.

- **Crear un servidor básico (FastMCP):**
  - `Chapter3/src/mcp_server_example.py` define un servidor sencillo con un tool `greet(name: str)`.
  - Ejecución típica:
    ```bash
    # Desde la raíz del repo (tras uv sync)
    cd Chapter3/src/
    fastmcp run mcp_server_example.py:mcp
    # HTTP (opcional)
    fastmcp run mcp_server_example.py:mcp --transport http --port 8000
    ```
- **Probar el servidor (cliente FastMCP):**
  - En el notebook `Chapter3/chapter_3.ipynb` hay un ejemplo con `Client("http://localhost:8000/mcp")` que llama al tool `greet`.
- **Generar un servidor MCP desde un OpenAPI:**
  - `Chapter3/src/mcp_server_from_openapi_spec.py` muestra cómo:
    1) Cargar `openapi.json` de un API (ej. un FastAPI local) y
    2) Crear un servidor MCP con `FastMCP.from_openapi(...)` usando un `httpx.AsyncClient`.
  - Requisitos: que el API objetivo esté corriendo y accesible.
- **Servidor FastAPI de ejemplo:**
  - `Chapter3/src/fastapi_server_example.py` implementa CRUD en memoria con FastAPI.
  - Exporta OpenAPI en `http://127.0.0.1:8000/openapi.json` al levantar el servidor.

---

## Cómo ejecutar los ejemplos

Antes de empezar, asegúrate de haber hecho `uv sync` y de estar usando el entorno (`source .venv/bin/activate` si no usas `uv run`).

- **FastAPI (CRUD + OpenAPI):**
  1. Instala Uvicorn si hace falta:
     ```bash
     uv add "uvicorn[standard]"
     ```
  2. Ejecuta el servidor de ejemplo:
     ```bash
     uv run python Chapter3/src/fastapi_server_example.py
     # o (si tienes uvicorn):
     uv run uvicorn Chapter3.src.fastapi_server_example:app --reload --host 127.0.0.1 --port 8000
     ```
  3. Verifica:
     - Salud: `http://127.0.0.1:8000/health`
     - OpenAPI: `http://127.0.0.1:8000/openapi.json`

- **FastMCP (servidor básico):**
  ```bash
  cd Chapter3/src/
  uv run fastmcp run mcp_server_example.py:mcp
  # HTTP (opcional)
  uv run fastmcp run mcp_server_example.py:mcp --transport http --port 8000
  ```

- **FastMCP desde OpenAPI:**
  1. Asegura que un API (por ejemplo el FastAPI anterior) está corriendo en `http://127.0.0.1:8000`.
  2. En otra terminal:
     ```bash
     uv run python Chapter3/src/mcp_server_from_openapi_spec.py
     ```

- **Cliente de prueba (desde notebook):**
  - Abre `Chapter3/chapter_3.ipynb` y ejecuta la celda que crea `Client("http://localhost:8000/mcp")` y llama al tool `greet`.

---

## Estructura del repositorio

```
Chapter1/
  chapter_1.ipynb
  src/
    comic.png
    security-schema.png
    security.jpeg
Chapter2/
  chapter_2.ipynb
Chapter3/
  chapter_3.ipynb
  src/
    fastapi_server_example.py
    mcp_server_example.py
    mcp_server_from_openapi_spec.py
pyproject.toml
README.md
```

---

## Dependencias clave

Definidas en `pyproject.toml`:

- `fastapi`
- `fastmcp`
- `ipykernel`

Instálalas con:

```bash
uv sync
```

---

## Referencias

- Model Context Protocol — https://modelcontextprotocol.io/docs/getting-started/intro
- Repositorio oficial de servidores MCP — https://github.com/modelcontextprotocol/servers
- Gemini CLI — https://github.com/google-gemini/gemini-cli
- Context7 — https://context7.com/
- TaskMaster AI — https://www.task-master.dev/
- FastMCP — https://gofastmcp.com/getting-started/quickstart

