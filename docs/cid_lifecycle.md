# CID Lifecycle

## Overview

Content Identifiers (CIDs) provide immutable references to payment intent blueprints stored in Filecoin.

## Lifecycle Stages

### 1. Creation
Intent server receives payment request and constructs blueprint object containing:
- User/agent ID
- Asset details
- Transaction amount
- Slippage tolerance
- Target blockchain

### 2. Storage
Filecoin storage module:
- Serializes blueprint to JSON
- Generates unique CID (currently `bafk{uuid}` format)
- Persists to storage (local filesystem in PoC)

### 3. Propagation
Server returns CID to client, which:
- Uses CID to track transaction
- Passes CID to settlement adapter
- References CID in all related operations

### 4. Settlement Reference
Chain adapters embed CID in settlement events:
- Base L2 transactions include CID metadata
- Solana program accounts reference CID
- Enables cross-chain verification

### 5. Verification
Audit system retrieves:
- Original blueprint via CID
- Settlement event via chain + CID
- Validates consistency

### 6. Persistence
CID remains permanent identifier:
- Enables historical audits
- Supports compliance queries
- Provides dispute resolution evidence
