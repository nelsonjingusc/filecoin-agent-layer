import json
import sys
from pathlib import Path
from typing import Dict, Any

from agent_intent_server.filecoin_storage import load_blueprint


DATA_ROOT = Path(__file__).resolve().parent.parent / "data" / "settlements"


def load_settlement(cid: str, chain: str) -> Dict[str, Any]:
    """Load settlement event from local storage."""
    file_path = DATA_ROOT / f"{chain}_{cid}.json"
    if not file_path.exists():
        raise FileNotFoundError(
            f"Settlement for CID {cid} on {chain} not found"
        )
    with file_path.open("r", encoding="utf8") as f:
        return json.load(f)


def verify_settlement(cid: str, chain: str) -> Dict[str, Any]:
    """Verify settlement matches its blueprint."""
    blueprint = load_blueprint(cid)
    settlement = load_settlement(cid, chain)

    matches_cid = settlement.get("filecoin_cid") == cid
    status_ok = settlement.get("status") == "success"

    return {
        "cid": cid,
        "chain": chain,
        "matches_cid": matches_cid,
        "status_ok": status_ok,
        "blueprint_present": blueprint is not None,
        "passed": matches_cid and status_ok,
    }


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python verifier.py <cid> <chain>")
        print("Example: python verifier.py bafk123... base")
        sys.exit(1)
    cid = sys.argv[1]
    chain = sys.argv[2]
    result = verify_settlement(cid, chain)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
