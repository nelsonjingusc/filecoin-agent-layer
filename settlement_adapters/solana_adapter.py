import json
import sys
from pathlib import Path
from datetime import datetime, UTC


DATA_ROOT = Path(__file__).resolve().parent.parent / "data" / "settlements"
DATA_ROOT.mkdir(parents=True, exist_ok=True)


def execute_settlement(cid: str) -> dict:
    """Simulate Solana settlement with Filecoin CID reference."""
    event = {
        "chain": "solana",
        "filecoin_cid": cid,
        "tx_hash": f"0xsol{cid[-12:]}",
        "status": "success",
        "timestamp": datetime.now(UTC).isoformat(),
    }
    file_path = DATA_ROOT / f"solana_{cid}.json"
    with file_path.open("w", encoding="utf8") as f:
        json.dump(event, f, indent=2)
    return event


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python solana_adapter.py <cid>")
        sys.exit(1)
    cid = sys.argv[1]
    event = execute_settlement(cid)
    print("Solana settlement:")
    print(json.dumps(event, indent=2))


if __name__ == "__main__":
    main()
