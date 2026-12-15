"""One Spreadsheet Formula That Saves an Hour — entry writer.

Writes the entry text to /output/entry.txt (gate: 1-1000 chars),
falling back to a local entry.txt when /output is not writable.
"""

ENTRY = """Ledger rows missing from the bank — Google Sheets
Paste F2 (spills F:G, keep empty). A:B=ledger ID|Amount, D=bank IDs, row 2 down:
=FILTER(A2:B1000,ISNA(MATCH(A2:A1000,D2:D1000,0)),A2:A1000<>"")
Example:
Ledger: L1|50; L2|75; L3|20; L4|30
Bank IDs D2:D3: L1, L3
Result F2:G3: L2|75
L4|30
(No unmatched rows → #N/A: that error means "all matched".)
Use when: month-end reconciliation — only unmatched rows appear, live as bank data lands, vs eyeballing 800 rows.
Checklist:
- Wrong range: statement past row 1000 makes matched rows look missing. Extend D + A:B together.
- ID text vs number: "001" won't match 1. Format both ID columns as text first.
- Blank ledger rows excluded by A2:A1000<>""; blank bank rows harmless. Amount, no ID = never matches; give it one.
- Duplicate IDs fool it: two ledger rows, one ID, both match one bank line — make IDs unique. Matched ID, wrong amount also passes unseen; spot-check amounts.
- #REF! = spill F:G blocked. Clear it; notes go outside the result."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        print(f"wrote local entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
