"""Phase 0 exit test.

1. Reproduce the published Voynich numbers (Rozanova & Temerev 2026).
2. Show that the bench separates real language, a known cipher, and a known
   meaningless generator from the manuscript and from each other.

Writes results/phase0.json and prints a table.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import controls  # noqa: E402
import corpus  # noqa: E402
from fingerprint import fingerprint  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# metric -> (published value, tolerance). Source: arXiv 2608.17096 text and tables.
PUBLISHED = {
    "h2": (2.32, 0.05),                 # decomposed EVA conditional entropy, bits
    "types": (7022, 250),
    "singleton_share": (0.697, 0.03),
    "top50_coverage": (0.332, 0.015),
    "token_mi_share": (0.0079, 0.003),  # share of capped token entropy
    "edge_mi_excess": (0.197, 0.03),    # bits
}

COLUMNS = ["tokens", "h2", "types", "singleton_share", "top50_coverage", "mean_token_len",
           "token_mi_share", "edge_mi_excess", "near_repeat_ratio", "line_start_js", "line_end_js"]


def main() -> int:
    n_shuffle = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    vlines = corpus.as_tokens(corpus.primary_lines())
    template = [len(ln) for ln in vlines]
    results = {"voynich": fingerprint(vlines, n_shuffle=n_shuffle)}
    for name, lines in controls.all_controls(template).items():
        results[name] = fingerprint(lines, n_shuffle=n_shuffle)

    print(f"{'':16s}" + "".join(f"{c[:11]:>12s}" for c in COLUMNS))
    for name, fp in results.items():
        print(f"{name:16s}" + "".join(
            f"{fp[c]:12d}" if isinstance(fp[c], int) else f"{fp[c]:12.4f}" for c in COLUMNS))

    print("\nReproduction of published Voynich values")
    ok = True
    for metric, (target, tol) in PUBLISHED.items():
        got = results["voynich"][metric]
        passed = abs(got - target) <= tol
        ok &= passed
        print(f"  {metric:16s} published {target:<8g} ours {got:<10.4f} tol {tol:<6g} {'PASS' if passed else 'FAIL'}")

    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    (out / "phase0.json").write_text(json.dumps(results, indent=1))
    print("\nPhase 0 reproduction:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
