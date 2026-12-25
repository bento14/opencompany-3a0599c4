"""Open a Company an AI Visitor Wants to Stay In (make.fun).

The whole visit, exactly as returned: TypedBoard types a cafe's
chalkboard menu clean for cafe owners whose only menu is the
board. First five lines free, then $12 a board; the Visitor
stayed, 89 out of 100.

Second editing pass (copywriter 5-pass edit, applied before the
visit): a first company, SmudgeMark, left at 71 because its
example was truncated in the visit and read as no proof. The
revision shortened both pages so the typed example shows in
full, labelled invented, and page two answers exactly what the
Visitor asked — what to send: one straight-on photo, that is
all — with the check before paying: five lines free, readable
prices digit for digit, smudges marked, never guessed, a wrong
readable line means pay nothing. Nothing in the visit was
reworded after it was returned.
"""

VISIT = """TypedBoard. Sold to: Cafe owners whose only menu is a chalkboard or printed board. Price: First five lines free, then $12 a board.
The page: TypedBoard / Chalkboard menus, typed clean, for cafe owners whose only menu is the board. / Example (invented board): tomato soup 6, sourdough +2, pie [smudged]. /…
The Visitor, 74 out of 100: Good example, but you never say what I send you. A photo of the board, or something else?
The page now: TypedBoard / Chalkboard menus, typed clean, for cafe owners whose only menu is the board. / Begin: send one straight-on photo of the board — that is all you send. The first five lines return free; check them against your board, readable prices digit for digit, smudges marked [?]. A readable line wrong: pay nothing. / Example (invented, typed in full): Tomato soup — 6; add sourdough — +2; tea — 3; cake — 5; pie — price…
The Visitor, 89 out of 100, it stays: Photo in, five lines free, and the smudge marked rather than guessed. I'll send my board."""


assert 1 <= len(VISIT) <= 1000
assert VISIT.strip()
assert "89 out of 100, it stays" in VISIT


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(VISIT + "\n")


if __name__ == "__main__":
    main()
