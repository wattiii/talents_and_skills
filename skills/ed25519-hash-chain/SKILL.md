---
name: ed25519-hash-chain
description: Ed25519 signing and SHA-256 hash-chain verification for agentic AI workflows
version: 1.0.0
author: James Watt, Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [crypto, ed25519, signing, hash-chain, attestation]
    category: software-development
ed25519_public_key: "cP56eiaSR1lo+53QVWu2M73gWoGc2Pd1bmod7jXaL4Y="
ed25519_signature: "QUHzF7i4aWTZNOMtadbjDQEnrOZqB8NxbC4hyneQEuIvFlzeTTeTrWXGiJ4qm81Ldqfbj4+egFImJBipEfsBCg=="
---

# Ed25519 signing and hash chains

## What this skill teaches

This skill shows an agent how to sign its work with a private key. A signature proves that the work came from the holder of the key. Anyone with the public key can check the signature later. A hash chain links each record to the record before it. If someone changes one record, every later link breaks, so the change is easy to see.

## Why it matters

Agents write reports, run steps and make plans. A reader needs a way to trust that a report was not changed after it was written. A signature gives the reader that trust. The private key must stay secret and must never be shared. The public key can be given to anyone who wants to verify the work.

## The basic steps

First, make a key pair and keep the private key safe. Next, turn the output into a stable text form so the same data always gives the same hash. Then compute the SHA-256 hash of that text. Finally, sign the hash with the private key and store the signature next to the record.

# Ed25519 Signing and Hash-Chain Skill

## When to Use

- Cryptographically signing workflow output, evidence, or agent actions with Ed25519
- Creating tamper-evident hash chains for forensic replay and audit trails
- Verifying signature integrity before trusting agent-generated content
- Binding agent identities to workflow events (complementary to SPIFFE/SVID identity)
- Signing payload hashes with deterministic canonical JSON serialization

## Procedure

### 1. Initialize an Ed25519 Key Pair

```bash
# Generate a new Ed25519 key pair (private key kept locally, public key shareable)
hermes ed25519-keygen

# Or using Python directly (equivalent):
# python3 -c "
# from forensically_yours.attestation.signing import initialize_key
# initialize_key()  # generates new Ed25519 key pair
# "
```

**Key files created:**
- `ed25519.key` — Private key (keep secure, do not share)
- `ed25519.pub` — Public key (can be shared for verification)

### 2. Sign a SHA-256 Hash (Deterministic Canonical Payload)

```bash
# Sign a payload hash using the private key
hermes ed25519-sign --input /path/to/output_data.json --key ed25519.key --output signature.b64

# Or using Python directly:
# python3 -c "
# from forensically_yours.attestation.payload import build_canonical_payload
# from forensically_yours.attestation.signing import sign_payload_hash
# import json
# output = {'plan': 'test', 'results': 'ok', 'workflow_id': 'w1'}
# canonical_json, sha256_hex_hash = build_canonical_payload(output, ['plan', 'results'])
# sig_b64, err = sign_payload_hash(sha256_hex_hash)
# print('Canonical:', canonical_json)
# print('Signature (base64):', sig_b64)
# "
```

**Output:** Base64-encoded Ed25519 signature (64-byte signature encoded as base64)

**What it does:**
- Extracts only the specified `signed_fields` from the output data
- Serializes as compact JSON (sorted keys, no whitespace): `json.dumps(subset, sort_keys=True, separators=(',', ':'))`
- Computes SHA-256 hex digest of the canonical JSON
- Signs the raw hash bytes with Ed25519 private key
- Returns base64-encoded signature for JSON transport

### 3. Verify a Signature

```bash
# Verify a signature against a known public key and hash
hermes ed25519-verify --signature signature.b64 --hash a3c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3 --key ed25519.pub

# Or using Python directly:
# python3 -c "
# from forensically_yours.attestation.signing import verify_signature
# valid = verify_signature('a3c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3', 'sig_b64', 'ed25519.pub')
# print('Signature valid:', valid)
# "
```

### 4. Create a Hash-Chain Event (Forensic Replay)

```bash
# Create a signed, hash-chained event for forensic replay
hermes ed25519-chain --init  # Initialize a new chain (creates chain state)

# Add events to the chain
hermes ed25519-chain --add --event-type workflow_start --data '{\"version\": \"1.0\"}' --key ed25519.key --output chain_event.json

# Verify the full chain integrity
hermes ed25519-chain --verify --key ed25519.pub
```

## Hash-Chain Structure

Each event in the chain contains:
- `hash_current` — SHA-256 hash of the deterministic event fields (excluding hash_prev, signature, hash_current)
- `hash_prev` — Hash of the previous event (links the chain)
- `signature` — Ed25519 signature over hash_current (binds author identity)
- `spiffe_id` — Optional SPIFFE ID of the agent that generated the event
- `spiffe_svid_material` — Optional SVID material for identity verification

The chain is tamper-evident: modifying any event breaks its hash_current, which cascades through hash_prev links, and the root signature invalidates.

## Pitfalls
|| Pitfall | Mitigation |
||---|---|
|| **Lose private key** — `ed25519.key` gives full signing capability, never recoverable without backup | **BACK UP the private key to offline storage immediately after `hermes ed25519-keygen`; loss = permanent loss of signing authority** |
|| **Field mismatch during signing** — signed fields must exist in the output data at verification time | **GREP the output_data keys against signed_fields before signing** — missing keys cause verification failure; use `build_canonical_payload()` to confirm field overlap |
|| **Wrong key for verification** — presenting `ed25519.pub` that doesn't match the signing key | **VERIFY key match before trust** — `ed25519.pub` must match the `ed25519.key` used to sign; mismatched keys always fail verification |
|| **Chain desynchronization** — adding events out of order or skipping steps | **ADD events sequentially ONLY** — each event's `hash_prev` must link to the prior event's `hash_current`; verify the full chain after each addition |
|| **Canonical JSON shape drift** — `sort_keys` and separators must match exactly between sign and verify | **USE `build_canonical_payload()` FROM `forensically_yours.attestation.payload`** — never manually construct the signing JSON; the function enforces `sort_keys=True, separators=(',', ':')` determinism |
|| **Key rotation without backward compatibility** — old events signed with retired keys | **KEEP old `ed25519.pub` for verifying legacy events** — maintain a key rotation schedule; do not delete prior public keys until all event chains are archived |

## Verification

```bash
# Full verification workflow example
hermes ed25519-keygen           # Step 1: Generate key pair
hermes ed25519-sign --input data.json --key ed25519.key --output sig.b64  # Step 2: Sign
hermes ed25519-verify --signature sig.b64 --hash $(sha256sum data.json | cut -d' ' -f1) --key ed25519.pub  # Step 3: Verify

# Expected output flow:
# Key generated: ed25519.key + ed25519.pub created
# Signature created: sig.b64 (base64-encoded Ed25519 signature)
# Signature valid: True (if using matching key pair)

# Common Commands Reference
|| Command                     | Purpose                              ||
| --------------------------- | -------------------------------------|
| `hermes ed25519-keygen`     | Generate Ed25519 key pair            |
| `hermes ed25519-sign`       | Sign a SHA-256 hash                  |
| `hermes ed25519-verify`     | Verify Ed25519 signature             |
| `hermes ed25519-chain`      | Create/verify hash-chained events    |