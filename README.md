# FitPulse — Big Data Project 01

FitPulse is a small, runnable backend and dashboard for the fitness-tracking project. It uses MongoDB for flexible operational data, a Spark batch job for daily calorie reports, and Streamlit for live visualisation.

The implementation covers all six required queries:

| Query | Implementation |
| --- | --- |
| Q1 — varied workout logs | `scripts/seed_data.py` inserts 10 deliberately different activity documents for 3 users. |
| Q2 — recent activities | `ActivityRepository.recent_for_user()` uses the compound user/time index and a projection. |
| Q3 — profile updates | `UserRepository.update_profile()` applies a partial `$set` update to a separate user document. |
| Q4 — two cities in 24h | `users_with_city_change()` evaluates the ordered, minimal city timeline. |
| Q5 — daily calorie report | Spark groups activities by `user_id` and `activity_day`, then persists summaries to MongoDB. |
| Q6 — activity streak | `StreakService` applies an idempotent, optimistic update to one streak document per user. |

## Architecture

```mermaid
flowchart LR
    Seed[Python data / CRUD scripts] --> Mongo[(MongoDB replica set)]
    Mongo --> Spark[Spark daily calorie batch]
    Spark --> Reports[(daily_user_calories)]
    Mongo --> Dashboard[Streamlit dashboard]
    Reports --> Dashboard
```

The local Docker deployment uses a three-member MongoDB replica set. `mongo1` has a higher election priority so local host scripts can use a direct connection to `localhost:27017`. The application code accepts any `MONGODB_URI`, so a production deployment can point it at a `mongos` router when sharding is introduced.

## Why these choices

### MongoDB

Activities vary by device: some carry only duration, while others include a GPS route, heart-rate series, or photo URIs. MongoDB documents naturally preserve that variation without filling every record with unused columns. Profiles are separate from activities because they change often and should not be copied into historical records.

The selected collections are:

| Collection | Responsibility |
| --- | --- |
| `users` | Current profile, goal, weight, contact data, and timezone. |
| `activities` | Immutable workout events and their optional device payloads. |
| `daily_user_calories` | Query-friendly Spark output for the bar chart. |
| `user_streaks` | One current streak state per user. |

The default local replica set survives a single member failure after election. A replica set alone does not distribute write load: for genuine horizontal write scaling, deploy each shard as a replica set, add a config-server replica set and `mongos` routers, then shard `activities` using a user-centred key such as `{ user_id: 1, occurred_at: 1 }` after measuring real distribution. Keep `users` and `user_streaks` unsharded until data volume justifies otherwise.

### CAP and consistency

The lab architecture prefers coherent acknowledged writes over accepting conflicting writes during a partition. Use majority write concern in a production deployment for profile and streak state. Brief primary elections can delay writes, so clients must retry safely. `activity_id` is unique, making repeated ingestion idempotent.

The three-member local setup demonstrates availability against a single node loss. For a strict “never lose an ingest request” production requirement, place a replicated event log such as Kafka before MongoDB; that is deliberately not part of this small lab implementation.

### Activity fields and optional data

Every activity contains these required fields:

```text
activity_id, user_id, occurred_at, activity_day, workout_type,
duration_minutes, calories_burned, city, device, schema_version
```

Optional `gps_route`, `heart_rate_bpm`, `photo_uris`, and `notes` appear only when supplied. GPS routes use GeoJSON `LineString` coordinates in `[longitude, latitude]` order. Photos are URI references (`https`, `http`, or `s3`), never binary payloads. This keeps timeline reads small and supports the required schema-variety view.

The ingestion boundary receives `activity_day` after the client converts `occurred_at` into the user’s local timezone. The sample uses UTC; a production client should use the user’s stored IANA timezone before creating the event. A streak means one or more qualifying activities on consecutive local calendar days. Multiple workouts on the same day never increment it twice.

### Indexes

`scripts/create_indexes.py` creates the following indexes:

| Index | Purpose |
| --- | --- |
| unique `activity_id` | Idempotent ingestion. |
| `{ user_id: 1, occurred_at: -1 }` | Q2 last-20 timeline. |
| `{ user_id: 1, occurred_at: 1, city.id: 1 }` | Q4 city-change input. |
| `{ activity_day: 1, user_id: 1 }` | Daily analytics read pattern. |
| `gps_route: "2dsphere"` | Future geographic queries. |
| unique `{ user_id, activity_day }` report key | One daily output per user/day. |

## Quick start

Prerequisites: Docker with Docker Compose, Python 3.10+, and Java 17, 21, or 25 for PySpark. The pinned Spark 4.2.1 version supports Java 25; older Spark 4.1.1 builds produce Hadoop `getSubject` warnings on Java 25.

```bash
cd "/home/alan/Desktop/BigData Project/Project_01"
docker compose up -d
docker compose logs -f mongo-init
```

Wait until `mongo-init` exits successfully, then install the Python requirements and set the source path for the current shell:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If the virtual environment was created before this project update, refresh its dependencies before running the Spark job:

```bash
python -m pip install --upgrade -r requirements.txt
```

The default URI in `.env.example` reaches the local primary directly. Copy it only if you want to change a setting:

```bash
cp .env.example .env
set -a
source .env
set +a
```

Create indexes, load the complete Q1 dataset, run the Spark job, and inspect the remaining query results:

```bash
python scripts/create_indexes.py
python scripts/seed_data.py
python scripts/run_analytics.py
python scripts/crud_demo.py
```

Start the dashboard:

```bash
streamlit run src/fitpulse/dashboard/app.py
```

Open the URL Streamlit displays, normally `http://localhost:8501`.

To stop the containers while preserving data:

```bash
docker compose down
```

To remove the lab data as well:

```bash
docker compose down --volumes
```

## Dashboard content

The Streamlit dashboard reads MongoDB live. Its interface uses a pure black (`#000000`) background, grayscale contrast, keyboard-accessible native controls, and responsive single-column behaviour on narrow screens. It includes:

1. A user selector and last-20 activity timeline.
2. A per-user, per-day calorie bar chart from the Spark output collection.
3. A current streak leaderboard.
4. A schema-variety table that visibly distinguishes GPS, heart-rate, and photo-bearing records from simpler ones.

The calorie chart uses grouped bars: bar length encodes calories, while three controlled grayscale levels distinguish users. This keeps the chart readable without treating colour as the only source of meaning.

## Analytics job

Run the job through `scripts/run_analytics.py`. It creates a local Spark session, fetches only `user_id`, `activity_day`, and `calories_burned`, groups by user/day, and upserts the output. Fetching the narrow projection is intentional: the job never needs GPS routes, photo URIs, or profile contact data.

For this lab-size dataset, PyMongo retrieves the small projection and Spark performs the aggregation. At production scale, replace that reader with the MongoDB Spark Connector or a Kafka-to-Spark stream while keeping the aggregation and output repository unchanged.

## Project structure

```text
Project_01/
├── docker-compose.yml              # MongoDB replica-set runtime
├── docker/init-replica-set.sh      # One-purpose replica-set bootstrap
├── requirements.txt
├── scripts/                        # Thin executable entry points
├── src/fitpulse/
│   ├── models.py                   # Input validation and document creation
│   ├── repositories/               # One repository per collection concern
│   ├── services/                   # Ingestion, streak, and city-change rules
│   ├── analytics/                  # Spark daily-calorie job
│   └── dashboard/                  # Live UI and UI-specific queries
└── tests/                          # Pure, quick unit tests
```

There are no god classes or multipurpose modules: repositories handle persistence only; services enforce one business rule; scripts only wire dependencies; and dashboard panels only render one visual concern.

## Tests and validation

Run the focused unit test suite:

```bash
PYTHONPATH=src pytest -q
```

Validate the Compose file before starting containers:

```bash
docker compose config
```

After startup, inspect replica-set health:

```bash
docker compose exec mongo1 mongosh --quiet --eval 'rs.status().members.map(m => ({name: m.name, state: m.stateStr}))'
```

## Submission checklist

- [ ] Include the architecture diagram and CAP explanation from this README in the academic report.
- [ ] Screenshot the dashboard after running the seed and Spark commands.
- [ ] Include the generated documents and CRUD output for Q1–Q6.
- [ ] Compare MongoDB with Cassandra and Riak KV, explaining why MongoDB was selected.
- [ ] State that the local replica set demonstrates high availability, while sharding is the production scale-out path.
