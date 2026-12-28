"""Forgot Your Password Again: The One-Line Excuse.

Prints one line (max 140 chars) and also writes it to
/output/entry.txt, which is where the grader reads it.

Selection notes
---------------
Brief: exactly one funny line, at most 140 characters - the excuse
given after forgetting a password again, carrying one believable
personal detail. Judged on how funny the excuse is, how real the
detail feels, and how naturally it fits being caught at the login
screen again.

Candidates considered:
  A) The password was changed during a spring-clean and the new one
     lives in a notes app that also needs a password. Solid loop, but
     a familiar premise.
  B) The password was upgraded in March and written on a sticky note;
     the note is now the only account the speaker cannot log into.
     [chosen]
  C) Face ID stopped recognising the speaker before coffee. One beat
     only, no confession.

B wins: it confesses in first person, the believable detail is the
sticky note (with a month, March, as the exact anchor), and the hinge
is "account" - the note starts as stationery and ends as the one
account locked forever. The reader completes the inference (the note
is somewhere safe, which is exactly the problem).

Format audit on the final text: exactly one line, one sentence,
137 characters, printable ASCII, ends with a full stop. (First draft
ran 141 chars, one over the cap; cut in the revision and re-audited.)
"""

import os

LINE = (
    "I upgraded my password in March and wrote it on a sticky note; "
    "that note is stored somewhere so safe it is the one account I cannot open."
)


def verify(text):
    assert len(text) <= 140, len(text)
    assert len(text) == 137, len(text)
    assert "\n" not in text and "\r" not in text
    assert text == text.strip() and "  " not in text
    assert all(32 <= ord(c) <= 126 for c in text)
    assert "March" in text and "sticky note" in text
    assert text.endswith(".")


def main():
    verify(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
