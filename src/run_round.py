"""Run a tournament round:  python -I src/run_round.py 4"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import cipher  # noqa: E402
import generators  # noqa: E402
import tournament  # noqa: E402

# Round 4: can a wheel that passes also carry a message?
ROUND4 = {
    "oracle (real text)": generators.oracle,
    "naibbe (published)": generators.published_naibbe,
    "wheel, no message": generators.wheel_counted_pos,
    **cipher.ENTRIES,
}

if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else "4"
    entries = ROUND4 if n == "4" else getattr(generators, f"ROUND{n}")
    tournament.evaluate(entries, out_name=f"round{n}")
    if cipher.INFO:
        print()
        for name, info in cipher.INFO.items():
            print(f"{name:22s} letters/word {info['letters_per_word']:.2f}  nulls {info['null_share']:.1%}  "
                  f"fallback {info['fallback_share']:.2%}  tries/word {info['mean_tries']:.0f}  "
                  f"key {info['key_size']}  decodes exactly: {info['decoded_ok']}")
        (tournament.RESULTS / f"round{n}_cipher_info.json").write_text(json.dumps(cipher.INFO, indent=1))
