"""SQLite project state store for AIE-MDLC."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_REL = Path(".mdlc") / "mdlc.sqlite3"

SCHEMA = """
CREATE TABLE IF NOT EXISTS project (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  name TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS stage_state (
  stage INTEGER PRIMARY KEY,
  status TEXT NOT NULL DEFAULT 'pending',
  updated_at TEXT
);
CREATE TABLE IF NOT EXISTS budgets (
  stage INTEGER PRIMARY KEY,
  limit_amount REAL,
  spent REAL NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS runs (
  id TEXT PRIMARY KEY,
  stage INTEGER NOT NULL,
  step TEXT NOT NULL,
  actor TEXT NOT NULL,
  status TEXT NOT NULL,
  budget_limit REAL NOT NULL DEFAULT 0,
  cost REAL NOT NULL DEFAULT 0,
  code_rev TEXT,
  env TEXT,
  inputs TEXT,
  outputs TEXT,
  next_action TEXT,
  created_at TEXT NOT NULL,
  finished_at TEXT
);
CREATE TABLE IF NOT EXISTS artifacts (
  id TEXT PRIMARY KEY,
  stage INTEGER NOT NULL,
  version INTEGER NOT NULL DEFAULT 1,
  state TEXT NOT NULL DEFAULT 'valid',
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS artifact_versions (
  artifact_id TEXT NOT NULL,
  version INTEGER NOT NULL,
  stage INTEGER NOT NULL,
  state TEXT NOT NULL,
  created_at TEXT NOT NULL,
  PRIMARY KEY (artifact_id, version)
);
CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  stage INTEGER NOT NULL,
  run_id TEXT,
  reviewer TEXT NOT NULL,
  scope TEXT NOT NULL,
  inputs TEXT NOT NULL,
  checks TEXT NOT NULL,
  outcome TEXT NOT NULL,
  notes TEXT,
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS approvals (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  gate TEXT NOT NULL,
  decision TEXT NOT NULL,
  actor TEXT NOT NULL,
  version TEXT,
  scope TEXT,
  conditions TEXT,
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL,
  actor TEXT,
  action TEXT NOT NULL,
  detail TEXT
);
CREATE TABLE IF NOT EXISTS review_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  stage INTEGER NOT NULL,
  run_id TEXT,
  kit TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending',
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS decisions (
  id TEXT PRIMARY KEY,
  stage INTEGER NOT NULL,
  text TEXT NOT NULL,
  status TEXT NOT NULL,
  owner TEXT,
  evidence TEXT,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS hypotheses (
  id TEXT PRIMARY KEY,
  stage INTEGER NOT NULL,
  text TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open',
  evidence TEXT,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS artifact_deps (
  artifact_id TEXT NOT NULL,
  depends_on TEXT NOT NULL,
  PRIMARY KEY (artifact_id, depends_on)
);
CREATE TABLE IF NOT EXISTS testsets (
  name TEXT PRIMARY KEY,
  path TEXT NOT NULL,
  stage INTEGER NOT NULL,
  policy TEXT NOT NULL,
  sha256 TEXT,
  created_at TEXT NOT NULL
);
"""

MIGRATIONS = {
    "testsets": {"sha256": "ALTER TABLE testsets ADD COLUMN sha256 TEXT"},
}

STAGES = range(1, 16)


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def db_path(project: Path) -> Path:
    return Path(project) / DB_REL


def connect(project: Path) -> sqlite3.Connection:
    path = db_path(project)
    if not path.exists():
        raise SystemExit(f"not an mdlc project (run `python3 -m mdlc init`): {project}")
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    for table, columns in MIGRATIONS.items():
        existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}
        for column, sql in columns.items():
            if column not in existing:
                conn.execute(sql)
    return conn


def init(project: Path, name: str, budgets: dict[int, float] | None = None) -> Path:
    path = db_path(project)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        conn.executescript(SCHEMA)
        ts = now()
        conn.execute("INSERT OR IGNORE INTO project (id, name, created_at) VALUES (1, ?, ?)", (name, ts))
        for stage in STAGES:
            conn.execute("INSERT OR IGNORE INTO stage_state (stage, status, updated_at) VALUES (?, 'pending', ?)", (stage, ts))
            conn.execute("INSERT OR IGNORE INTO budgets (stage, limit_amount, spent) VALUES (?, ?, 0)", (stage, None))
        for stage, limit in (budgets or {}).items():
            conn.execute("UPDATE budgets SET limit_amount = ? WHERE stage = ?", (limit, stage))
        event(conn, "system", "init", json.dumps({"name": name, "budgets": budgets or {}}))
        conn.commit()
    finally:
        conn.close()
    return path


def event(conn: sqlite3.Connection, actor: str, action: str, detail: str = "") -> None:
    conn.execute("INSERT INTO events (ts, actor, action, detail) VALUES (?, ?, ?, ?)", (now(), actor, action, detail))


def rows(conn: sqlite3.Connection, sql: str, params: tuple = ()) -> list[dict]:
    return [dict(row) for row in conn.execute(sql, params).fetchall()]
