"""Software Engineering (PEC-CSE-311G) Full Unit 1-4 Revision Verifier.

Runs the automated Unit 1 numerical checks alongside Unit 2-4 checks
without duplicating verification logic.
"""

from __future__ import annotations

import unit1_revision_verifier
import unit2_to_4_revision_verifier


def main() -> None:
    print("=== Running SE Unit 1 Verification ===")
    unit1_revision_verifier.main()
    print("\n=== Running SE Unit 2-4 Verification ===")
    unit2_to_4_revision_verifier.main()
    print("\nALL SE UNIT 1-4 VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
