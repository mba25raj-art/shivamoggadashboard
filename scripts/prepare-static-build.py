"""Record hashes for a source-built dashboard and its unchanged reviewed data."""
import hashlib
import json
from pathlib import Path

project = Path(__file__).resolve().parents[1]
dist = project / "dist"
snapshot = (project / "src/data.json").read_bytes()
snapshot_hash = hashlib.sha256(snapshot).hexdigest()
snapshot_name = f"snapshot.{snapshot_hash}.json"
html = (dist / "index.html").read_bytes()
assert f'content="{snapshot_hash}"'.encode() in html, "Source snapshot fingerprint missing"
(dist / snapshot_name).write_bytes(snapshot)
(dist / ".nojekyll").touch()

def entry(name, data):
    return {"path": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}

manifest = {
    "version": 1,
    "kind": "source-build-v1",
    "html": entry("index.html", html),
    "snapshot": entry(snapshot_name, snapshot),
    "sourceSnapshotSha256": snapshot_hash,
    "sourceRuntimeSha256": hashlib.sha256((project / "protected-runtime.json").read_bytes()).hexdigest(),
}
(dist / "data-app-build.json").write_text(json.dumps(manifest, indent=2) + "\n")
print("Source build and reviewed data fingerprints recorded.")
