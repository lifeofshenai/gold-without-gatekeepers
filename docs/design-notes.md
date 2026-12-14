# Design Notes — Gold Without Gatekeepers v0.1

## Why this shape
Most existing gold traceability systems require miners to submit data into platforms controlled by intermediaries. This design inverts that: the miner holds the keys and the records. Buyers and verifiers receive only what the miner chooses to disclose.

## Key technical choices
- **Ed25519 signatures**: Fast, small, suitable for low-power devices.
- **Evidence hashing**: The raw evidence never needs to leave the miner's device. Only a cryptographic commitment is shared.
- **Reciprocal receipts**: Both parties sign. This creates mutual accountability rather than one-sided claims.
- **Coarse location only**: Exact GPS is optional and never required for verification.
- **Offline-first**: All creation and signing happens locally. Sync is opportunistic.

## What this version deliberately does not do
- Full mobile app
- Encrypted storage layer
- Multi-hop chain of custody beyond basic linking
- Integration with specific national registries
- Production key management or recovery

These are left for later iterations with real cooperatives.

## Threat considerations (early)
- Miner loses device → need future key recovery or cooperative backup model
- False witness claims → evidence hashing allows later challenge if witness can be contacted
- Weight inflation → independent verification can flag mismatches across receipts
- Location exposure → protocol never requires precise coordinates

## Next steps for real use
1. Test with actual cooperative members on basic Android phones.
2. Add simple QR or NFC sharing for offline transfer of signed records.
3. Build a lightweight verifier web page that works without an account.
4. Engage with one or more responsible-sourcing groups to review the model.
