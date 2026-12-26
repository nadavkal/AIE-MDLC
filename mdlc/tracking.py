"""Local-first MLflow tracking / file-backed registry adapter.

Uses MLflow's local file tracking when `mlflow` is installed in the project Conda
environment, and a JSON-compatible local store otherwise. Remote MLflow is an
optional future adapter, not implemented here.
"""

from __future__ import annotations

import json
import uuid
from pathlib import Path

from . import core, store


def base_dir(project: Path) -> Path:
    return store.db_path(project).parent / "mlflow"


def backend() -> str:
    import importlib.util

    return "mlflow" if importlib.util.find_spec("mlflow") else "local-json"


def _load(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text())


def _save(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True))
    tmp.replace(path)


def log_run(
    project: Path,
    experiment: str,
    name: str,
    params: dict | None = None,
    metrics: dict | None = None,
    artifacts: list | None = None,
) -> dict:
    params, metrics, artifacts = params or {}, metrics or {}, artifacts or []
    b = backend()
    if b == "mlflow":
        import mlflow

        uri = (base_dir(project) / "mlruns").resolve().as_uri()
        mlflow.set_tracking_uri(uri)
        mlflow.set_experiment(experiment)
        with mlflow.start_run(run_name=name) as run:
            mlflow.log_params(params)
            mlflow.log_metrics(metrics)
            for art in artifacts:
                if Path(art).exists():
                    mlflow.log_artifact(str(art))
            return {
                "backend": "mlflow",
                "tracking_uri": uri,
                "experiment": experiment,
                "run_id": run.info.run_id,
            }
    run_id = "local_" + uuid.uuid4().hex[:12]
    record = {
        "run_id": run_id,
        "experiment": experiment,
        "run_name": name,
        "params": params,
        "metrics": metrics,
        "artifacts": artifacts,
        "created_at": store.now(),
    }
    path = base_dir(project) / "runs.json"
    runs = _load(path, [])
    runs.append(record)
    _save(path, runs)
    return {"backend": "local-json", "store": str(base_dir(project)), "tracking_uri": "file://" + str(base_dir(project)), **record}


def register_model(project: Path, model: str, run_id: str, note: str = "") -> dict:
    path = base_dir(project) / "registry.json"
    reg = _load(path, {"models": {}})
    versions = reg["models"].setdefault(model, [])
    runs = _load(base_dir(project) / "runs.json", [])
    if not any(r["run_id"] == run_id for r in runs):
        raise core.MdlcError(f"unknown tracking run: {run_id}")
    version = len(versions) + 1
    versions.append(
        {"version": version, "run_id": run_id, "note": note, "aliases": [], "created_at": store.now()}
    )
    _save(path, reg)
    return {"model": model, "version": version, "run_id": run_id, "backend": backend()}


def promote(project: Path, model: str, version: int, alias: str = "champion") -> dict:
    if alias == "champion":
        conn = store.connect(project)
        try:
            approval = conn.execute(
                """SELECT * FROM approvals WHERE gate = 'stage12_release'
                   AND decision = 'approved' ORDER BY id DESC LIMIT 1"""
            ).fetchone()
        finally:
            conn.close()
        if not approval:
            raise core.MdlcError(
                "human_approval_required: champion alias promotion requires an approved stage12_release gate"
            )
        if approval["version"] and approval["version"] != str(version):
            raise core.MdlcError(
                f"human_approval_required: approved version {approval['version']} != requested {version}"
            )
    path = base_dir(project) / "registry.json"
    reg = _load(path, {"models": {}})
    versions = reg["models"].get(model, [])
    target = next((v for v in versions if v["version"] == version), None)
    if not target:
        raise core.MdlcError(f"unknown model version: {model}@{version}")
    for v in versions:
        v["aliases"] = [a for a in v["aliases"] if a != alias]
    target["aliases"].append(alias)
    _save(path, reg)
    return {"model": model, "version": version, "alias": alias, "backend": backend()}


def show(project: Path) -> dict:
    d = base_dir(project)
    return {
        "backend": backend(),
        "runs": _load(d / "runs.json", []),
        "registry": _load(d / "registry.json", {"models": {}}),
    }
