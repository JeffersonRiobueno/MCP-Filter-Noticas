# News Filter MCP

Un servidor MCP (Model Context Protocol) para filtrar y buscar noticias recientes usando NewsAPI y SerpAPI.

## Instalación

1. Clona el repositorio.
2. Instala dependencias: `pip install -e .`
3. Configura las claves API en `.env`:
   - NEWSAPI_KEY: Tu clave de NewsAPI.org
   - SERPAPI_KEY: Tu clave de SerpAPI.com

## Uso

Ejecuta el servidor MCP:

```bash
python -m src.main
```

O con Docker (primero construye la imagen):

```bash
docker build -t news-filter-mcp .
```

### Configurar en Claude Desktop

1. Abre Claude Desktop.
2. Ve a Settings > Developer > Edit Config.
3. Agrega el MCP server en el archivo de configuración (e.g., `claude_desktop_config.json`):
   ```json
   {
     "mcpServers": {
       "news-filter": {
         "command": "docker",
         "args": ["run", "--rm", "-i", "news-filter-mcp"],
         "env": {
           "NEWSAPI_KEY": "tu_clave_newsapi",
           "SERPAPI_KEY": "tu_clave_serpapi"
         }
       }
     }
   }
   ```
4. Reinicia Claude Desktop.

### Configurar en VSCode/GitHub Copilot

1. Instala la extensión MCP si es necesario (busca "MCP" en marketplace).
2. Agrega el server en settings.json de VSCode:
   ```json
   "mcp.servers": {
     "news-filter": {
       "command": "docker",
       "args": ["run", "--rm", "-i", "news-filter-mcp"],
       "env": {
         "NEWSAPI_KEY": "tu_clave_newsapi",
         "SERPAPI_KEY": "tu_clave_serpapi"
       }
     }
   }
   ```

El MCP expone herramientas para que Claude o VSCode las usen:

- `search_news(topic)`: Busca noticias con NewsAPI.
- `search_news_serp(topic)`: Busca noticias con SerpAPI.

Formato de salida: JSON con lista de objetos conteniendo title, description, summary, url, publishedAt, source.

## Ejemplos

- "Muéstrame las 5 noticias más recientes de IA."
- "Busca noticias sobre ciberseguridad en español."