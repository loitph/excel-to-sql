# Excel Insights

A small learning project: Python reads 5 Excel files, pandas cleans and summarises them,
PostgreSQL stores the results, and a Streamlit app shows them with SQL queries and lets you chat with an AI about them.

## Start

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/) (on Windows, use WSL). Start it, then:

```bash
./start.sh                # build the image again, then start. Use this after you change the code.
./start.sh --skip-build   # start with the image from last time, which is faster (short: -s)
```

Open <http://localhost:8501> when the log says the app is ready. The logs of all containers stay in the
terminal, and `Ctrl+C` stops them all.

`start.sh` runs `docker compose up`, which starts 3 containers one after another:

| Container | What it does |
| --- | --- |
| `db` | PostgreSQL. Its files are kept in a Docker volume, so they survive a restart. |
| `analysis` | Reads and cleans the Excel files with pandas, saves them in `db`, then stops. |
| `app` | The web app. Starts only when the analysis has finished without errors. |

## AI keys

The chat page uses Cloudflare Workers AI, which has a free daily allowance. Put your keys in `.env`:

```
CF_ACCOUNT_ID=...
CF_API_TOKEN=...
CF_AI_MODEL=@cf/zai-org/glm-4.7-flash
```

Your questions and the summary tables are sent to Cloudflare. The Excel files and the cleaned sales are not.

## Database

The database user, password and name are `insights` unless you set `POSTGRES_USER`, `POSTGRES_PASSWORD`
and `POSTGRES_DB` in `.env` (see `.env.example`). To look at the data yourself while the project runs:

```bash
docker compose exec db psql -U insights
```

```sql
\dt                                     -- list the tables
SELECT * FROM by_year;
SELECT region, SUM(revenue) FROM sales GROUP BY region;
```

| Table | One row per |
| --- | --- |
| `sales` | cleaned sales line, with product, store and customer details |
| `by_year`, `by_region`, `by_month` | year / region / month, with target and last year |
| `by_category`, `by_segment`, `by_channel`, `by_product` | year and category / segment / channel / product |

Every run of the analysis drops the tables and fills them again, so the database always matches the Excel files.
To delete the database completely: `docker compose down --volumes`.

## Files

```
start.sh                     runs everything in Docker
Dockerfile                   the image for the Python code
compose.yaml                 the 3 containers: db, analysis, app
backend/analysis.py          Excel files -> pandas cleaning and summaries -> DTOs -> database
backend/models.py            the DTOs: one class per kind of row
backend/schema.sql           the database tables
backend/database.py          connects to PostgreSQL and saves the DTOs
backend/queries.py           SQL queries that return DTOs, for the web app and the chat
backend/chatbot.py           question + summary tables -> AI answer
frontend/app.py              the web app and its menu
frontend/project_card.html   the card above the header that links to GitHub
frontend/analysis_page.py    numbers, charts and tables
frontend/chat_page.py        the chat
data/input/                  the 5 Excel files
```

## How the data flows

```
5 Excel files -> analysis.py (pandas) -> DTOs -> database.py -> PostgreSQL
PostgreSQL -> queries.py (SQL) -> DTOs -> Analysis page
                                       -> Chat page -> AI
```

pandas does all the cleaning. The web app never reads files: it asks the database with SQL,
for example `SELECT * FROM by_product WHERE year = 2026 ORDER BY revenue DESC LIMIT 10`.

A DTO (data transfer object) is a small class in `backend/models.py` that only carries one row,
for example `YearSummary(year=2026, revenue=1669497.4, ...)`. Its fields have the same names as the
columns of its table, so a mistake in a name shows up at once as an error.

## Use new data

Replace the files in `data/input` (same file, sheet and column names) and run `./start.sh --skip-build`.
The container reads `data/input` straight from your computer, so new Excel files need no build.
