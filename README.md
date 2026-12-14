# Gold Without Gatekeepers
## Open Protocol for Miner-Controlled Provenance and Reciprocal Trust

**Version:** 0.1.0 (early reference implementation)  
**License:** Apache-2.0  
**Status:** Prototype / research implementation — not production-ready or field-tested

An open, offline-first protocol that allows artisanal miners and cooperatives to create, retain, and selectively share verifiable provenance records. Miners control their own credibility instead of renting it from intermediaries.

### Core principles
- **Miner control**: Records live with the miner or cooperative, not a central platform.
- **Reciprocal trust**: Every transfer records what the miner delivered *and* what the buyer acknowledged.
- **Selective disclosure**: Sensitive data (exact location, commercial terms) stays private; only what the miner chooses is shared.
- **Independent verification**: Anyone can check consistency, detect duplicates or gaps, without needing full data.
- **Offline-first**: Works on basic phones with intermittent connectivity.
- **Open**: Code, specification, and verification tools are public.

### What this repository contains
- `spec/` — Protocol specification
- `src/` — Reference implementation (Python)
- `examples/` — Example records and verification demos
- `docs/` — Design notes and threat model

### Quick start
```bash
cd gold-without-gatekeepers
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/demo.py
```

### Intended use
This is a starting point for discussion, testing, and iteration with mining cooperatives. It is deliberately minimal so that communities can inspect, fork, and adapt it.

Built as an early technical artifact for open development of miner-controlled provenance systems.
