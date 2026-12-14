"""
Gold Without Gatekeepers — Reference Implementation v0.1
Miner-controlled provenance protocol (early prototype)
"""

import hashlib
import json
import uuid
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ed25519
from pydantic import BaseModel, Field


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()


class KeyPair:
    def __init__(self):
        self.private_key = ed25519.Ed25519PrivateKey.generate()
        self.public_key = self.private_key.public_key()

    @property
    def public_key_hex(self) -> str:
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        ).hex()

    def sign(self, message: str) -> str:
        sig = self.private_key.sign(message.encode())
        return sig.hex()

    @staticmethod
    def verify(public_key_hex: str, message: str, signature_hex: str) -> bool:
        try:
            pub = ed25519.Ed25519PublicKey.from_public_bytes(bytes.fromhex(public_key_hex))
            pub.verify(bytes.fromhex(signature_hex), message.encode())
            return True
        except Exception:
            return False


class Lot(BaseModel):
    lot_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    miner_id: str
    weight_grams: float
    purity_estimate: Optional[float] = None
    created_at: str = Field(default_factory=now_iso)
    evidence_hashes: List[str] = []
    location_zone: Optional[str] = None  # coarse only
    signature: Optional[str] = None

    def to_signable(self) -> str:
        data = self.model_dump(exclude={"signature"})
        return json.dumps(data, sort_keys=True)

    def sign(self, keypair: KeyPair):
        self.signature = keypair.sign(self.to_signable())

    def verify(self) -> bool:
        if not self.signature:
            return False
        return KeyPair.verify(self.miner_id, self.to_signable(), self.signature)


class TransferReceipt(BaseModel):
    receipt_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    lot_id: str
    from_miner: str
    to_buyer: str
    weight_grams: float
    miner_statement: str
    buyer_acknowledgement: str
    miner_signature: Optional[str] = None
    buyer_signature: Optional[str] = None
    timestamp: str = Field(default_factory=now_iso)
    previous_receipt_id: Optional[str] = None

    def miner_signable(self) -> str:
        data = {
            "lot_id": self.lot_id,
            "from_miner": self.from_miner,
            "to_buyer": self.to_buyer,
            "weight_grams": self.weight_grams,
            "miner_statement": self.miner_statement,
            "timestamp": self.timestamp,
            "previous_receipt_id": self.previous_receipt_id,
        }
        return json.dumps(data, sort_keys=True)

    def buyer_signable(self) -> str:
        data = {
            "lot_id": self.lot_id,
            "from_miner": self.from_miner,
            "to_buyer": self.to_buyer,
            "weight_grams": self.weight_grams,
            "buyer_acknowledgement": self.buyer_acknowledgement,
            "timestamp": self.timestamp,
        }
        return json.dumps(data, sort_keys=True)

    def sign_miner(self, keypair: KeyPair):
        self.miner_signature = keypair.sign(self.miner_signable())

    def sign_buyer(self, keypair: KeyPair):
        self.buyer_signature = keypair.sign(self.buyer_signable())

    def verify(self) -> bool:
        miner_ok = KeyPair.verify(self.from_miner, self.miner_signable(), self.miner_signature or "")
        buyer_ok = KeyPair.verify(self.to_buyer, self.buyer_signable(), self.buyer_signature or "")
        return miner_ok and buyer_ok


class Verifier:
    """Independent verification tools — no sensitive data required."""

    @staticmethod
    def check_lot(lot: Lot) -> Dict[str, Any]:
        return {
            "lot_id": lot.lot_id,
            "signature_valid": lot.verify(),
            "has_evidence": len(lot.evidence_hashes) > 0,
            "weight_grams": lot.weight_grams,
        }

    @staticmethod
    def check_receipt(receipt: TransferReceipt) -> Dict[str, Any]:
        return {
            "receipt_id": receipt.receipt_id,
            "both_signatures_valid": receipt.verify(),
            "weight_grams": receipt.weight_grams,
        }

    @staticmethod
    def detect_weight_inconsistency(lots: List[Lot], receipts: List[TransferReceipt]) -> List[str]:
        issues = []
        lot_weights = {l.lot_id: l.weight_grams for l in lots}
        for r in receipts:
            if r.lot_id in lot_weights and abs(r.weight_grams - lot_weights[r.lot_id]) > 0.01:
                issues.append(f"Weight mismatch on lot {r.lot_id}: declared {lot_weights[r.lot_id]}, transferred {r.weight_grams}")
        return issues


def create_evidence_hash(evidence_text: str) -> str:
    """Hash evidence so only the commitment is shared, not the raw data."""
    return sha256(evidence_text)
