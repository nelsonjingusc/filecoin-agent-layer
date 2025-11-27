import json
import sys
from pathlib import Path
from datetime import datetime, UTC


DATA_ROOT = Path(__file__).resolve().parent.parent / "data" / "settlements"
DATA_ROOT.mkdir(parents=True, exist_ok=True)


def execute_settlement(cid: str) -> dict:
    """Simulate Base L2 settlement with Filecoin CID reference."""
    event = {
        "chain": "base",
        "filecoin_cid": cid,
        "tx_hash": f"0xbase{cid[-12:]}",
        "status": "success",
        "timestamp": datetime.now(UTC).isoformat(),
    }
    file_path = DATA_ROOT / f"base_{cid}.json"
    with file_path.open("w", encoding="utf8") as f:
        json.dump(event, f, indent=2)
    return event


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python base_adapter.py <cid>")
        sys.exit(1)
    cid = sys.argv[1]
    event = execute_settlement(cid)
    print("Base settlement:")
    print(json.dumps(event, indent=2))


if __name__ == "__main__":
    main()
