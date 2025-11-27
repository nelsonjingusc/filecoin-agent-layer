import json
import uuid
from pathlib import Path
from typing import Any, Dict


DATA_ROOT = Path(__file__).resolve().parent.parent / "data" / "filecoin"
DATA_ROOT.mkdir(parents=True, exist_ok=True)


def generate_fake_cid() -> str:
    """Generate Filecoin-style CID for local development.

    Note: Production should use actual Filecoin storage APIs.
    """
    return f"bafk{uuid.uuid4().hex}"


def store_blueprint(blueprint: Dict[str, Any]) -> str:
    """Persist blueprint to local storage and return its CID."""
    cid = generate_fake_cid()
    file_path = DATA_ROOT / f"{cid}.json"
    with file_path.open("w", encoding="utf8") as f:
        json.dump(blueprint, f, indent=2)
    return cid


def load_blueprint(cid: str) -> Dict[str, Any]:
    """Retrieve blueprint by CID."""
    file_path = DATA_ROOT / f"{cid}.json"
    if not file_path.exists():
        raise FileNotFoundError(f"Blueprint for CID {cid} not found")
    with file_path.open("r", encoding="utf8") as f:
        return json.load(f)
