# Database Schema

The default database is SQLite at `data/traffic.db`, configured through `TRAFFIC_DATABASE_URL`. SQLAlchemy initializes the schema at application startup.

## Physical tables

### `users`

| Column | Type | Notes |
|---|---|---|
| `id` | integer primary key | Account identifier. |
| `username` | string(80), unique/indexed | Login name. |
| `password_hash` | string(256) | Scrypt hash; never plain-text password. |
| `role` | string(20) | `admin` or `analyst`. |
| `active` | boolean | Authentication requires an active account. |
| `created_at` | timezone-aware datetime | Account creation time. |

### `records`

| Column | Type | Notes |
|---|---|---|
| `id` | integer primary key | Record identifier. |
| `kind` | string(40), indexed | Logical record category such as `camera`, `analysis`, `vehicle_counts`, or `incident_review`. |
| `owner_id` | nullable foreign key to `users.id` | Optional owner reference. |
| `label` | string(180) | Human-readable label. |
| `payload` | text JSON | Evolving feature-specific fields. |
| `created_at` | timezone-aware datetime, indexed | Record creation time. |

### `activity_logs`

| Column | Type | Notes |
|---|---|---|
| `id` | integer primary key | Log identifier. |
| `username` | string(80) | Actor name. |
| `action` | string(120) | Action label. |
| `details` | text | Optional bounded detail. |
| `created_at` | timezone-aware datetime | Activity time. |

## Important distinction

Cameras, analyses, vehicle counts, forecasts, and incident review events are **logical record kinds** in the shared `records` table. They are not separate physical tables. Database migrations, retention enforcement, backup/restore, and encryption at rest are not currently implemented.
