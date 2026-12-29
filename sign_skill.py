#!/usr/bin/env python3
"""Sign a SKILL.md with Ed25519 on YOUR machine (Constrained Talent, https://constrainedtalent.com). Nothing is
sent anywhere; the private key is never printed. Needs Python 3 and:  python3 -m pip install cryptography
Usage:  python3 sign_skill.py path/to/SKILL.md [--key ~/.ctlb/ed25519.key]

First run makes a key pair and stores the private key (mode 600) at the key path, outside any repo.
It adds `ed25519_public_key: "..."` and `ed25519_signature: "..."` lines to the front matter (replacing
old ones), signing the file exactly as the verifier checks it. Then commit and push the file yourself.
"""
import argparse
import base64
import os
import re
import stat
import sys

from cryptography.hazmat.primitives import serialization as S
from cryptography.hazmat.primitives.asymmetric import ed25519

KEY_LINE = re.compile(r'^[ \t]*ed25519[_-]public[_-]key:[^\n]*\n?', re.M)
SIG_LINE = re.compile(r'^[ \t]*ed25519[_-]signature:[^\n]*\n?', re.M)


def load_or_make_key(path):
    path = os.path.expanduser(path)
    if os.path.exists(path):
        return ed25519.Ed25519PrivateKey.from_private_bytes(base64.b64decode(open(path).read().strip()))
    os.makedirs(os.path.dirname(path), mode=0o700, exist_ok=True)
    key = ed25519.Ed25519PrivateKey.generate()
    raw = base64.b64encode(key.private_bytes(S.Encoding.Raw, S.PrivateFormat.Raw, S.NoEncryption())).decode()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, stat.S_IRUSR | stat.S_IWUSR)
    with os.fdopen(fd, "w") as f:
        f.write(raw + "\n")
    print(f"Made a new private key at {path} (back it up; never commit or share it).")
    return key


def sign_text(text, key):
    """Return the file text with a public key line and a signature line added right under it."""
    text = text.replace("\r\n", "\n")
    text = SIG_LINE.sub("", KEY_LINE.sub("", text))
    m = re.match(r'(---\n)(.*?\n)(---\n)', text, re.S)
    if not m:
        raise SystemExit("No front matter (--- ... ---) found at the top of the file; add one first.")
    pub = base64.b64encode(key.public_key().public_bytes(S.Encoding.Raw, S.PublicFormat.Raw)).decode()
    body = m.group(2).rstrip("\n") + "\n" + f'ed25519_public_key: "{pub}"\n'
    unsigned = m.group(1) + body + m.group(3) + text[m.end():]
    sig = base64.b64encode(key.sign(unsigned.encode("utf-8"))).decode()
    return unsigned.replace(f'ed25519_public_key: "{pub}"\n', f'ed25519_public_key: "{pub}"\ned25519_signature: "{sig}"\n', 1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--key", default="~/.ctlb/ed25519.key")
    a = ap.parse_args(argv)
    key = load_or_make_key(a.key)
    text = open(a.skill, encoding="utf-8", newline="").read()
    open(a.skill, "w", encoding="utf-8", newline="\n").write(sign_text(text, key))
    print(f"Signed {a.skill}. Now commit and push it, then take a quiz on it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
