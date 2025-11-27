# Architecture Overview

This project implements a multi-chain payment system with Filecoin-based audit trails.

## Flow

1. **Intent Submission**: Agents submit payment intents via FastAPI server
2. **Blueprint Creation**: Server generates immutable blueprint with Filecoin CID
3. **Settlement Execution**: Chain-specific adapters (Base/Solana) record CID on-chain
4. **Verification**: Audit system validates settlement against stored blueprint

## Key Components

### Intent Server
- Receives structured payment requests
- Generates content-addressable blueprints
- Returns CID for downstream tracking

### Filecoin Storage
- Local PoC implementation using filesystem
- Production would integrate actual Filecoin APIs
- Ensures immutable audit records

### Settlement Adapters
- Chain-specific transaction logic
- Embeds Filecoin CID in settlement events
- Currently supports Base L2 and Solana

### Audit Verifier
- Cross-references blueprint and settlement
- Validates CID consistency
- Confirms transaction success

## Extension Points

- Real Filecoin network integration
- Additional blockchain support
- Enhanced validation logic
- Risk management rules
