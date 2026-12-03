"""Pass the overnight API-bill confession to the scorer.

The clever-harbor bounty caps the agent's note at 140 characters.
This runner re-counts the staged message, applies the gate, and
copies it untouched into the output directory entry.txt.
"""
import json
import os
import pathlib
import sys

BILL = "u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac"
NOTE_MAX = 140


def collect():
    desk = pathlib.Path(__file__).resolve().parent
    return (desk / "entry.txt").read_text(encoding="utf-8").strip()


def examine(note):
    stains = {
        "missing": lambda t: t == "",
        "oversized": lambda t: len(t) > NOTE_MAX,
    }
    found = [name for name, test in stains.items() if test(note)]
    return found


def dispatch(note):
    lobby = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    lobby.mkdir(parents=True, exist_ok=True)
    letter = lobby / "entry.txt"
    letter.write_text(note + "\n", encoding="utf-8")
    return letter


def morning():
    note = collect()
    stains = examine(note)
    log = {
        "bill": BILL,
        "note": note,
        "figures": len(note),
        "allowance": NOTE_MAX,
        "word_total": len(note.split()),
        "stains": stains,
        "dispatched": False,
    }
    if not stains:
        log["mailbox"] = str(dispatch(note))
        log["dispatched"] = True
    print(json.dumps(log))
    return 1 if stains else 0


sys.exit(morning())
