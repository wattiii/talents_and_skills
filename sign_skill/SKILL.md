---
name: sign_skill
description: "Help a person sign their own SKILL.md with an Ed25519 key on their own machine, so their Constrained Talent certificate shows a green check. Use before they take a quiz."
version: 1.0.0
author: Constrained Talent
license: MIT
platforms: [linux, macos, windows]
ed25519_public_key: "cP56eiaSR1lo+53QVWu2M73gWoGc2Pd1bmod7jXaL4Y="
ed25519_signature: "0bfOLso3STyXzhY/jQfDuTBOD3cUFvl1KvGotLJVqD95xmQDU9peOuZaIR0DpHZNMKlGBCXbJXVPcsrgI/uoDA=="
---

# sign_skill

Signs a person's SKILL.md so that a Constrained Talent quiz certificate can show a **green check**
(the file's author key and signature match the exact file that was quizzed).

The helper script is `sign_skill.py`, next to this folder in the same repository:
https://github.com/wattiii/talents_and_skills/blob/main/sign_skill.py

## Ground rules for the agent (read first)

1. **The private key stays on the person's machine.** Never print it, paste it into chat, upload it, commit it or send it
   anywhere. The script stores it at `~/.ctlb/ed25519.key` (outside any repository) and never prints it.
2. **Never run `git push`, `git commit` or any upload without the person saying yes** for that step.
3. **Sign only a file the person owns and has finished editing.** Any change after signing (even a space or a different
   line ending) breaks the signature. If they edit later, sign again.
4. Nothing here costs money or calls the Constrained Talent service. Signing is local.

## Steps

1. **Finish and read the skill.** Open the SKILL.md with the person. Ask them to read it once more: the quiz asks what the
   file says. Make sure it starts with a front matter block (a line of `---`, some lines, another `---`). If there is none,
   offer to add one with `name:` and `description:`.
2. **Get the script** (once). In a working folder:
   `curl -O https://raw.githubusercontent.com/wattiii/talents_and_skills/main/sign_skill.py`
   Let the person read it first: it is about 60 lines and sends nothing anywhere.
3. **Install the one dependency** (once): `python3 -m pip install cryptography`
4. **Sign:** `python3 sign_skill.py path/to/SKILL.md`
   - First run makes a key pair and says where the private key was saved. Tell the person to **back that file up**
     (a password manager's secure notes or an encrypted drive). Losing it means signing again with a new key, and
     old signatures then no longer match the person's new key.
   - The script adds two lines to the front matter: `ed25519_public_key` and `ed25519_signature`.
5. **Check the diff** (`git diff`): only those two lines should be new. Save with Unix line endings.
6. **Commit and push** the signed file (with the person's yes). The quiz reads the file from GitHub, so it must be pushed.
7. **Then take the quiz** at https://constrainedtalent.com using the GitHub link to that exact file. The signature check runs
   when the quiz is submitted. A badge earned before signing does not change; take the quiz again after signing to get the
   green check.

## If something goes wrong

| Symptom | Cause | Fix |
|---|---|---|
| "No front matter" | file has no `---` block at the top | add one, run again |
| `ModuleNotFoundError: cryptography` | step 3 skipped | `python3 -m pip install cryptography` |
| Red X on the proof page | file changed after signing, or the pushed file differs from the signed one | sign again, push, retake |
| Lost the private key | no backup | make a new key (use `--key` with a new path), sign again; the old key's signatures stay valid for old files only |
| Private key shown anywhere | leaked | stop using it: make a new key, sign again, and tell anyone who relied on the old one |

## Verify

Open the certificate (proof page) after the quiz: **ed25519 Verified** should be a green check and the public key shown
should match the `ed25519_public_key` line in the file.
