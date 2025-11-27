from pydantic import BaseModel, Field
from typing import Optional


class EscrowIntent(BaseModel):
    """Payment intent submitted by an agent or user."""

    user_id: str = Field(..., description="User or agent identifier")
    asset: str = Field(..., description="Asset symbol (e.g., USDC, SUI)")
    amount: float = Field(..., gt=0, description="Transaction amount")
    max_slippage_bps: int = Field(
        ..., ge=0, le=10_000, description="Max slippage in basis points"
    )
    preferred_chain: str = Field(
        ..., description="Target blockchain (base, solana, sui, etc.)"
    )
    comment: Optional[str] = Field(
        None, description="Optional note"
    )


class EscrowBlueprint(BaseModel):
    """Immutable blueprint stored in Filecoin."""

    cid: str
    intent: EscrowIntent
    version: str = "0.1.0"
