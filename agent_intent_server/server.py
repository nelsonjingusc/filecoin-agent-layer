from fastapi import FastAPI
from agent_intent_server.models import EscrowIntent, EscrowBlueprint
from agent_intent_server.filecoin_storage import store_blueprint

app = FastAPI(title="Filecoin Agent Intent Server")


@app.get("/health")
def health_check() -> dict:
    """Basic health check endpoint."""
    return {"status": "ok"}


@app.post("/intent")
def submit_intent(intent: EscrowIntent) -> dict:
    """Process payment intent and store in Filecoin."""
    blueprint = EscrowBlueprint(cid="", intent=intent)
    blueprint_dict = blueprint.model_dump()
    cid = store_blueprint(blueprint_dict)
    return {"cid": cid, "status": "stored", "version": blueprint.version}
