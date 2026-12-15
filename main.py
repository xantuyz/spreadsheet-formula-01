"""Write the entry text for the spreadsheet-formula bounty.

The grader runs this file and reads /output/entry.txt. Locally, pass an
output directory as the first argument or set MAKEFUN_OUTPUT_DIR.
"""

import os
import sys
from pathlib import Path

ENTRY = """Reconcile all invoices, one formula (Sheets+Excel)
A:B invoices (ID, amount); D:E bank (ID, paid). In C2, drag down, filter C for not-OK.

=IF(A2="","",IF(COUNTIF($D:$D,A2)=0,"MISSING",IF(ROUND(B2-SUMIF($D:$D,A2,$E:$E),2)=0,"OK","DIFF "&TEXT(B2-SUMIF($D:$D,A2,$E:$E),"0.00"))))

Example (two lists side by side, row by row):
A ID     B Ours  D Bank   E Paid C Result
INV-101  250.00  INV-101  100.00  OK
INV-102  180.00  INV-101  150.00  OK
INV-103   99.50  INV-102  180.00  MISSING
INV-104   75.00  INV-104   70.00  DIFF 5.00
INV-101 paid twice (100+150); SUMIF totals splits first.
When to use it: month-end, matching hundreds of invoices to a bank export, not eyeballing both lists for an hour.
Error checklist:
- Delete any totals row under the export; whole columns swallow it.
- IDs must match exactly; trailing space or 001 vs 1 reads MISSING.
- Text amounts are ignored by SUMIF (false DIFF); convert to numbers.
- Dedupe A first; blanks stay blank. Semicolon locales: swap , for ;
"""


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Gate guard: the scorer accepts 1-1000 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise SystemExit(f"entry length {len(ENTRY)} outside gate 1-1000")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    # Read back so a truncated or re-encoded write fails here, not at grading.
    if path.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
