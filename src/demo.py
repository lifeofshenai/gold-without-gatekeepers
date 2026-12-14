"""
Demo of the Gold Without Gatekeepers protocol v0.1
Run: python src/demo.py
"""

from protocol import KeyPair, Lot, TransferReceipt, Verifier, create_evidence_hash


def main():
    print("=== Gold Without Gatekeepers — Demo ===\n")

    # Miner generates their own key (they control it)
    miner = KeyPair()
    buyer = KeyPair()
    print(f"Miner public key: {miner.public_key_hex[:16]}...")
    print(f"Buyer public key: {buyer.public_key_hex[:16]}...\n")

    # Locally witnessed evidence (stays with miner; only hash is shared)
    evidence = "Witnessed by cooperative leader at site on 2026-12-14. Approx 25g visible gold."
    evidence_hash = create_evidence_hash(evidence)

    # Miner creates a lot
    lot = Lot(
        miner_id=miner.public_key_hex,
        weight_grams=25.4,
        purity_estimate=0.85,
        evidence_hashes=[evidence_hash],
        location_zone="district-level-only",  # coarse, not exact GPS
    )
    lot.sign(miner)
    print("Lot created and signed by miner.")
    print(f"  Lot ID: {lot.lot_id}")
    print(f"  Signature valid: {lot.verify()}\n")

    # Reciprocal transfer receipt
    receipt = TransferReceipt(
        lot_id=lot.lot_id,
        from_miner=miner.public_key_hex,
        to_buyer=buyer.public_key_hex,
        weight_grams=25.4,
        miner_statement="I delivered 25.4 grams of the registered lot.",
        buyer_acknowledgement="I received 25.4 grams of the registered lot.",
    )
    receipt.sign_miner(miner)
    receipt.sign_buyer(buyer)
    print("Reciprocal transfer receipt created.")
    print(f"  Both signatures valid: {receipt.verify()}\n")

    # Independent verification (no need for the raw evidence)
    print("=== Independent Verification ===")
    print(Verifier.check_lot(lot))
    print(Verifier.check_receipt(receipt))
    issues = Verifier.detect_weight_inconsistency([lot], [receipt])
    print(f"Weight issues found: {issues if issues else 'None'}\n")

    print("Demo complete. Records are miner-controlled and independently verifiable.")


if __name__ == "__main__":
    main()
