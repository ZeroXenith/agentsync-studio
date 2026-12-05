"""Timestamped pre-sync backup snapshots and deterministic file rollback."""

from __future__ import annotations

import json
import uuid
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .models import SnapshotRecord


class SnapshotManager:
    """Manage reversible pre-sync file snapshots on disk."""

    def __init__(self, snapshot_dir: str | Path | None = None) -> None:
        default_dir = Path.home() / ".agentsync" / "snapshots"
        self.snapshot_dir = Path(snapshot_dir).resolve() if snapshot_dir else default_dir.resolve()

    def create_snapshot(
        self,
        files: Sequence[str | Path],
        source_agent: str,
        target_agent: str,
        note: str = "",
    ) -> SnapshotRecord:
        """Persist exact file bytes before mutating any target configuration."""
        stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        snap_id = f"{stamp}_{uuid.uuid4().hex[:8]}"
        snap_path = self.snapshot_dir / snap_id
        blobs_dir = snap_path / "blobs"
        blobs_dir.mkdir(parents=True, exist_ok=True)

        manifest_files: list[dict[str, Any]] = []
        recorded_paths: list[str] = []
        for idx, raw_file in enumerate(files):
            target = Path(raw_file).resolve()
            existed = target.is_file()
            blob_rel = f"blobs/{idx}.bak"
            if existed:
                (snap_path / blob_rel).write_bytes(target.read_bytes())
            manifest_files.append(
                {
                    "path": str(target),
                    "existed": existed,
                    "blob": blob_rel if existed else None,
                }
            )
            recorded_paths.append(str(target))

        created_at = datetime.now(UTC).isoformat()
        manifest = {
            "snapshot_id": snap_id,
            "created_at": created_at,
            "source_agent": source_agent,
            "target_agent": target_agent,
            "note": note,
            "entries": manifest_files,
        }
        (snap_path / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n",
            encoding="utf-8",
        )
        return SnapshotRecord(
            snapshot_id=snap_id,
            created_at=created_at,
            source_agent=source_agent,
            target_agent=target_agent,
            files=recorded_paths,
            note=note,
        )

    def list_snapshots(self) -> list[SnapshotRecord]:
        """List stored snapshots ordered from newest to oldest."""
        if not self.snapshot_dir.is_dir():
            return []
        records: list[SnapshotRecord] = []
        for folder in sorted(self.snapshot_dir.iterdir(), reverse=True):
            manifest_path = folder / "manifest.json"
            if not folder.is_dir() or not manifest_path.is_file():
                continue
            try:
                data = json.loads(manifest_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            entries = data.get("entries", [])
            records.append(
                SnapshotRecord(
                    snapshot_id=str(data.get("snapshot_id", folder.name)),
                    created_at=str(data.get("created_at", "")),
                    source_agent=str(data.get("source_agent", "")),
                    target_agent=str(data.get("target_agent", "")),
                    files=[str(e["path"]) for e in entries if isinstance(e, dict) and "path" in e],
                    note=str(data.get("note", "")),
                )
            )
        return records

    def rollback(self, snapshot_id: str) -> list[str]:
        """Restore every file recorded in ``snapshot_id`` to its pre-sync state."""
        clean_id = snapshot_id.strip()
        if not clean_id or "/" in clean_id or "\\" in clean_id or ".." in clean_id:
            raise ValueError(f"Invalid snapshot id: '{snapshot_id}'")
        snap_path = self.snapshot_dir / clean_id
        manifest_path = snap_path / "manifest.json"
        if not manifest_path.is_file():
            raise FileNotFoundError(f"Snapshot '{clean_id}' not found.")

        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        restored: list[str] = []
        for entry in data.get("entries", []):
            target = Path(entry["path"])
            if entry.get("existed"):
                blob_path = snap_path / str(entry["blob"])
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(blob_path.read_bytes())
                restored.append(str(target))
            else:
                if target.is_file():
                    target.unlink()
                restored.append(str(target))
        return restored
