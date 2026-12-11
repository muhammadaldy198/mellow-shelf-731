"""Silence-as-yes checks for the scheduler line.

The survivor pictures a scheduler whose stopping rule reads a year of
quiet back as consent to keep going, so the silence lands last as yes.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_LINE = (
    "My scheduler stops when you go quiet, "
    "but it filed a year of your silence under yes."
)


def expected() -> str:
    return FINAL_LINE


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("My scheduler stops when you go quiet")
    assert shipped.endswith("under yes.")
    assert shipped.count(".") == 1, shipped
    assert 1 <= len(shipped) <= 200
    assert shipped.strip() == shipped
    assert "\n" not in shipped


def verify_rule() -> None:
    assert "stops when you go quiet" in shipped
    assert "filed a year of your silence" in shipped
    assert shipped.count("silence") == 1
    assert "quiet" in shipped


def verify_load_bearing_pivot() -> None:
    assert shipped.endswith("under yes.")
    neutral = shipped.replace("under yes", "under no")
    assert neutral != shipped
    assert "under no" not in shipped
    # The last word is the consent label the whole line turns on:
    # swapping it for any other folder label kills the confession.
    assert shipped.rsplit(" ", 1)[-1] == "yes."
    for label in ("done", "closed", "archived"):
        assert shipped.replace("under yes", "under " + label) != shipped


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
    print("silence-as-yes checks passed")
