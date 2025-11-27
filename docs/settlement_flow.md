# Settlement Flow

## End-to-End Process

### Phase 1: Intent Submission
**Actor**: Payment agent or user
**Action**: POST to `/intent` endpoint with payment details
**Result**: Server returns CID and confirmation

```json
{
  "cid": "bafk4bea6f818f16...",
  "status": "stored",
  "version": "0.1.0"
}
```

### Phase 2: Settlement Execution
**Actor**: Client application
**Action**: Invoke chain-specific adapter with CID
**Options**:
- Base L2: `python settlement_adapters/base_adapter.py <CID>`
- Solana: `python settlement_adapters/solana_adapter.py <CID>`

**Result**: Settlement event with embedded CID

```json
{
  "chain": "base",
  "filecoin_cid": "bafk4bea6f818f16...",
  "tx_hash": "0xbase8f164714abbd",
  "status": "success",
  "timestamp": "2024-01-15T10:30:00+00:00"
}
```

### Phase 3: Verification
**Actor**: Audit system or compliance tool
**Action**: Run verifier against settlement
**Command**: `python audit_verifier/verifier.py <CID> <chain>`

**Checks**:
- Blueprint exists for CID
- Settlement references correct CID
- Transaction status is success
- Data consistency validated

**Result**: Verification report

```json
{
  "cid": "bafk4bea6f818f16...",
  "chain": "base",
  "matches_cid": true,
  "status_ok": true,
  "blueprint_present": true,
  "passed": true
}
```

## Error Handling

### Missing Blueprint
If CID not found in storage, verifier throws `FileNotFoundError`

### Missing Settlement
If settlement event missing, verifier throws `FileNotFoundError`

### Validation Failure
If CID mismatch or failed status, `passed: false` in verification result
