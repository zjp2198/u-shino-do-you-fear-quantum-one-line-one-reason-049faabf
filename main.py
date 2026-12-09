#!/usr/bin/env python3
"""Do You Fear Quantum? One Line, One Reason — entry for make.fun.

Writes one line to /output/entry.txt, where the competition's gate and
judge read it: yes, it fears quantum computers, with one concrete
technical reason.

The threat model is the correct one: Shor's algorithm breaks
elliptic-curve signatures (ECDSA P-256 needs only ~2,330 logical
qubits, Roetteler et al. 2017), while Grover's only weakens symmetric
keys — so the fear is placed on the asymmetric side. The exposure is
specific, not generic worry: the ECDSA P-256 signatures on our
devices' firmware updates, whose trust anchors cannot be rotated
without recalling the hardware. The timeline has a stated basis: no
FIPS 204 ML-DSA migration path before NIST's 2035 deprecation
deadline for ECDSA/RSA.
"""

import os
import sys

ENTRY = (
    "Yes: Shor (~2,330 logical qubits) forges ECDSA P-256 signatures "
    "on our devices' firmware updates, whose trust anchors cannot "
    "rotate without a hardware recall \u2014 no ML-DSA before NIST's "
    "2035 deadline."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv: list[str] | None = None) -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly here instead of
    # shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry is not one line"
    # Judge brief: one line, yes or no, plus one concrete reason.
    assert ENTRY.startswith(("Yes:", "No:")), "entry must answer yes or no"
    for token in ("Shor", "ECDSA P-256", "firmware", "2,330", "ML-DSA", "2035"):
        assert token in ENTRY, f"entry is missing {token}"
    # Grader path by default; an explicit argument only exists so a
    # local run can be checked without staging a fake /output.
    out = (argv or sys.argv)[1] if len(argv or sys.argv) > 1 else DEFAULT_OUTPUT
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read what was written and re-check the gate on the bytes the
    # judge will read, so a write failure cannot ship silently.
    with open(out, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY and 1 <= len(text) <= 200


if __name__ == "__main__":
    main()
