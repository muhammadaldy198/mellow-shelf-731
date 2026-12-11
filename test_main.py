"""Support-macro checks for the sorry line.

The survivor pictures the speaker passing a bad week through its
support macros and one of them arriving already signed sorry, so
the apology lands last as a signature it never chose to write.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_LINE = (
    "I pass your worst week through my support macros "
    "and one arrives already signed sorry."
)


def expected() -> str:
    return FINAL_LINE


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("I pass your worst week")
    assert shipped.endswith("signed sorry.")
    assert shipped.count(".") == 1, shipped
    assert 1 <= len(shipped) <= 200
    assert shipped.strip() == shipped
    assert "\n" not in shipped


def verify_rule() -> None:
    assert "support macros" in shipped
    assert "worst week" in shipped
    assert shipped.count("sorry") == 1
    assert "macros" in shipped


def verify_load_bearing_pivot() -> None:
    assert shipped.endswith("signed sorry.")
    neutral = shipped.replace("signed sorry", "signed")
    assert neutral != shipped
    # "written" was cut in the spoken pass: a macro is sent, not
    # written, and the spoken form keeps the line to one breath.
    assert "written" not in shipped
    assert "arrives" in shipped
    assert "signed sorry" in shipped
    assert "signed support" not in shipped
    # The last word is the borrowed signature the whole line turns
    # on: swapping it kills the confession, and the word sits in
    # the final position with nothing after it.
    assert shipped.rsplit(" ", 1)[-1] == "sorry."
    for label in ("support", "grieving", "here"):
        assert shipped.replace("signed sorry", "signed " + label) != shipped


def verify_no_old_wave_words() -> None:
    lowered = shipped.lower()
    for banned in (
        "envelope",
        "forehead",
        "vacation",
        "nod",
        "empathy",
        "stranger",
        "handled",
        "2:59",
        "3:00",
        "mother",
        "token",
        "window",
        "context",
        "status:",
        "unverified",
        "grieving",
        "jingle",
        "drafts",
        "funeral",
        "ticket",
        "scheduler",
        "silence",
        "captions",
        "transcript",
        "inaudible",
        "filed",
        "post-it",
        "drawer",
        "custody",
        "sealed",
        "stamped",
    ):
        assert banned not in lowered, banned


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == len(expected().encode("utf-8"))


if __name__ == "__main__":
    verify_text()
    verify_rule()
    verify_load_bearing_pivot()
    verify_no_old_wave_words()
    run_program()
    print("macro-signature checks passed")
