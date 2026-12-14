# Protocol Specification v0.1
## Gold Without Gatekeepers — Miner-Controlled Provenance

### 1. Goals
Enable artisanal miners to:
1. Register a gold lot with locally witnessed evidence.
2. Issue a digitally signed transfer receipt that records both sides of the transaction.
3. Selectively disclose only the information they choose.
4. Allow independent parties to verify consistency without seeing sensitive data.

### 2. Actors
- **Miner / Cooperative**: Creates and holds records. Controls keys.
- **Witness**: Local person or organization that attests evidence (can be offline).
- **Buyer / Aggregator**: Acknowledges receipt by countersigning.
- **Verifier**: Any independent party that checks records for consistency.

### 3. Core objects

#### 3.1 Lot
```
Lot {
  lot_id: string (UUID)
  miner_id: string (public key fingerprint)
  weight_grams: number
  purity_estimate: number (optional)
  created_at: ISO timestamp
  evidence_hashes: string[]          // hashes of witnessed evidence
  location_zone: string (optional, coarse)  // e.g. "district" level only
  signature: string                  // miner signature
}
```

#### 3.2 Transfer Receipt (reciprocal)
```
TransferReceipt {
  receipt_id: string
  lot_id: string
  from_miner: string
  to_buyer: string
  weight_grams: number
  miner_statement: string            // "I delivered X grams of lot Y"
  buyer_acknowledgement: string      // "I received X grams of lot Y"
  miner_signature: string
  buyer_signature: string
  timestamp: ISO timestamp
  previous_receipt_id: string | null // chain
}
```

#### 3.3 Evidence Record (optional, hashed)
Evidence itself stays with the miner. Only the hash is included in the Lot. Evidence can be photos, witness statements, GPS zone (coarse), etc.

### 4. Selective disclosure
A miner can generate a **Disclosure Bundle** containing only chosen fields + proofs:
- Proof of weight
- Proof of chain of custody
- Proof that evidence exists (hash) without revealing the evidence
- Coarse location only

Exact GPS or commercial price is never required to be public.

### 5. Verification rules (independent)
A verifier can check:
- Signatures are valid
- Weight conservation across transfers
- No duplicate lot_id claims
- Chain is continuous
- Evidence hashes are present (without needing the evidence itself)

### 6. Offline operation
- Records are created and signed locally.
- Sync happens later when connectivity is available.
- Conflict resolution prefers earlier timestamp + valid signature.

### 7. Openness
All code and this specification are open. Implementations may be forked. No proprietary lock-in is required to participate.
