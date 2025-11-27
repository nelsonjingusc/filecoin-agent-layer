from agent_intent_server.filecoin_storage import generate_fake_cid, store_blueprint
from pathlib import Path
import json


def test_generate_fake_cid_unique():
    """Ensure CID generation produces unique identifiers."""
    cid1 = generate_fake_cid()
    cid2 = generate_fake_cid()
    assert cid1 != cid2
    assert cid1.startswith("bafk")
    assert cid2.startswith("bafk")


def test_store_blueprint_creates_file(tmp_path, monkeypatch):
    """Verify blueprint storage creates file with correct content."""
    from agent_intent_server import filecoin_storage

    monkeypatch.setattr(filecoin_storage, "DATA_ROOT", tmp_path)

    blueprint = {"cid": "", "intent": {"user_id": "u"}, "version": "0.1.0"}
    cid = store_blueprint(blueprint)
    file_path = tmp_path / f"{cid}.json"
    assert file_path.exists()

    with file_path.open("r", encoding="utf8") as f:
        stored = json.load(f)
    assert stored["intent"]["user_id"] == "u"
