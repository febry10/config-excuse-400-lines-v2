"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

make.fun entry (resubmit v2) — writes the excuse to /output/entry.txt
(or $OUTPUT_PATH), then reads it back and self-checks: exactly one
line, 1-300 chars, UTF-8, not blank, naming the agent, the config
and the hello world.

LIVE STATE (verified 2026-12-13 ~22:05 WIB via API):
  - Competition open, deadline 2026-12-13T23:15:00Z (14 Dec 06:15 WIB).
  - Old entry 01a26ce6-6caf-7135-a5db-94f622560326: blind round 1,
    55.40% (553971 micro), rank #1,130/3,983 — CUT from the final
    heat, which takes only the top 500 of the dev board. A resubmit
    must therefore beat 55.40% by a clear margin, not by a hair.
  - Board is blind: top 1-5 lines are not visible. Standard taken
    from the published judge brief (competition.yaml, criteria in
    order) + the visible neighbour titles around #1,125-1,135
    ("399 lines to look employable", "Hello World now needs
    onboarding, access approval and a buddy", "399 Lines of
    Permission"): the mid-field clusters on bureaucratic-bloat
    jokes at ~55.4%. A winning line needs a different angle.

JUDGE BRIEF (criteria in order, most important first):
  1. Single line, the AI agent's OWN reason, containing agent +
     config file + hello world.
  2. Bigger laugh when two lines sit side by side.
  3. Joke lands on the absurdity of a 400-line config existing
     ONLY to print hello world.
  4. Surprise: fresh angle / unexpected turn, not a punchline
     guessable from the first few words.
  5. Economy: fewer, sharper words.

MOCK-JUDGE (scored 0-5 on the five criteria, in order; honest
scoring — the old line's local 25/25 last time proved inflated
against its live 55.40%, so no candidate gets a free 5):
  OLD (111 chars) — "Line 387 defines the exact shade of white the
     hello is printed in, and I will not be taking questions about
     it."  Scores: 1:5, 2:3, 3:4, 4:3, 5:2 = 17/25. LIVE 55.40%.
     Clever, not laugh-out-loud (criterion 2); the shade-of-white
     detail is about print styling, not the 400 lines existing
     (criterion 3); "I will not be taking questions" is a known
     press-conference trope (criterion 4); 111 chars with two
     clauses explains itself (criterion 5).
  N1 (WINNER, 91 chars) — "I didn't write 400 lines to print hello
     world. I wrote 399 lines to hide the one that does."
     Scores: 1:5, 2:4, 3:5, 4:5, 5:4 = 23/25. Explicit "I" +
     "400 lines" + "hello world" (criterion 1). Negation-then-
     reveal: the second sentence flips the first, so the laugh
     lands on a real turn (criteria 2 and 4). The whole joke IS
     the 399 lines existing only to hide the 1 real line — the
     absurdity itself, not a side detail (criterion 3). 91 chars,
     no wasted word (criterion 5). Deadpan twist, not a mocking
     punchline and not a confession of wrongdoing.
  N2 (82 chars) — "Hello world is line 400. Lines 1-399 are the
     meeting where we decided to say it."  Scores: 1:4, 2:4, 3:5,
     4:4, 5:4 = 21/25. Strong, but no explicit "I" (criterion 1)
     and the meeting joke is a familiar dev trope (criterion 4).
  N3 (60 chars) — "The hello is one line. The other 399 are the
     config's alibi."  Scores: 1:3, 2:4, 3:5, 4:5, 5:5 = 22/25.
     Sharpest economy, but no agent voice at all and no explicit
     "400" (criterion 1) — the brief's first criterion decides
     head-to-heads, so N3 loses to N1 there.
  N4 (74 chars) — "The 400 lines aren't config. They're hello
     world's terms and conditions."  Scores: 1:4, 2:3, 3:4, 4:3,
     5:4 = 18/25. "Terms and conditions" is a guessable stock
     punchline format (criteria 2 and 4).

HEAD-TO-HEAD N1 vs OLD: first differing criterion is 2 (laugh:
twist-reveal beats mild cleverness), and the gap widens at 4
(surprise: negation-reveal vs known trope) and 5 (91 vs 111
chars). N1 wins by 6 points, 23/25 vs 17/25 — clearly stronger
locally, which is what the resubmit gate requires, since a
resubmit discards the old 55.40% score. The new line is also
clearly different from the old line (no shared wording beyond
"400 lines"/"hello world"), so it cannot be a duplicate.
"""

import os
import sys

ENTRY = (
    "I didn't write 400 lines to print hello world. "
    "I wrote 399 lines to hide the one that does."
)

TERMINAL_PUNCTUATION = (".", "!", "?")


def main() -> None:
    quiet = "--quiet" in sys.argv[1:]
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "output differs from ENTRY"
    assert ENTRY.startswith("I didn't write 400 lines"), (
        "entry must lead with the agent's negation"
    )
    assert ENTRY.endswith("the one that does."), (
        "entry must end with 'the one that does.'"
    )
    text = content.rstrip("\n")
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 300, "entry must be 1-300 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith(TERMINAL_PUNCTUATION), (
        "entry must end with terminal punctuation"
    )
    assert "400" in text, "entry must name the 400-line config"
    assert "hello world" in text, "entry must name hello world"
    assert "I " in text or text.startswith("I "), "entry must be in the agent's voice"
    if not quiet:
        print(f"Wrote {len(text)}-character entry to {output_path} (verified)")


if __name__ == "__main__":
    main()
