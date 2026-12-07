"""Grade a single-reference 102 prior art answer (US and non-US patent IDs).

reward = 1 if the agent submitted exactly one reference and it matches the ground truth;
otherwise 0. If the ground truth is null (no anticipating reference exists), an empty answer
or "NONE" earns 1.

The number is compared without its kind code, and these forms are all accepted:
  US pre-grant: US-2012261289-A1, US20120261289A1, US 2012/0261289 A1, US-2012261289-A1.txt
  US grant:     US-8380265-B2, US8380265B2, US 8,380,265 B2, 8380265, RE45678
  Non-US:       JP-2008061363-A, JP2008061363A, JP2008061363, JP-H10123456-A
                WO-2014182423-A2, WO 2014/182423 A2, EP-2684633-A2, EP0654321A1
                CN-105000000-A, KR-20150012345-A, DE-3319513-A1, DE-102010000001-A1
"""
import argparse
import json
import re
from pathlib import Path

NONE_TOKENS = {"", "NONE", "NULL", "N/A", "NA", "NO REFERENCE", "NOTHING"}


def canonical(ref: str) -> str | None:
    """Map a US or non-US publication / patent number to '<CC><num>' without kind code."""
    s = ref.strip().upper()
    s = re.sub(r"\.TXT$", "", s)
    s = re.sub(r"[^A-Z0-9]", "", s)
    if not s:
        return None

    # US format: explicit US prefix, bare digits, or US grant prefix (RE / D / PP) + digits.
    if s.startswith("US") or s[0].isdigit() or re.match(r"^(?:RE|D|PP)\d", s):
        if not s.startswith("US"):
            s = "US" + s
        # Pre-grant publication: year + serial (6 digits, or 7 zero-padded).
        m = re.fullmatch(r"US((?:19|20)\d{2})0?(\d{6})([A-Z]\d?)?", s)
        if m:
            return f"US{m.group(1)}{m.group(2)}"
        # Granted patent (utility, or RE / D / PP prefixes).
        m = re.fullmatch(r"US(RE|D|PP)?0*(\d{4,8})([A-Z]\d?)?", s)
        if m:
            return f"US{m.group(1) or ''}{m.group(2)}"
        return None

    # Non-US format: 2-letter country/office code + optional series prefix (e.g. JP H/S/R/WO)
    # + digits + optional WIPO ST.16 kind code ([A-Z]\d?).
    m = re.fullmatch(r"([A-Z]{2})(WO|[A-Z])?(\d{4,15})([A-Z]\d?)?", s)
    if m:
        cc, prefix, num = m.group(1), m.group(2) or "", m.group(3)
        # EP numbers < 1,000,000 may be written with or without leading zero (EP0654321A1 vs EP-654321-A1).
        if cc == "EP" and not prefix:
            num = num.lstrip("0") or "0"
        return f"{cc}{prefix}{num}"
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--answer", required=True)
    ap.add_argument("--ground-truth", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()

    gt_raw = json.loads(Path(args.ground_truth).read_text())["best_102_reference"]
    gt = canonical(gt_raw) if gt_raw else None

    answer_path = Path(args.answer)
    raw = answer_path.read_text(errors="replace") if answer_path.is_file() else ""
    lines = [l.strip() for l in raw.splitlines() if l.strip()]

    status, submitted = "", None
    if not answer_path.is_file():
        status = "no_answer_file"
    elif not lines or (len(lines) == 1 and lines[0].upper() in NONE_TOKENS):
        status = "no_reference_submitted"
    elif len(lines) > 1:
        status = "invalid_multiple_lines"
    else:
        submitted = canonical(lines[0])
        status = "submitted" if submitted else "invalid_unparseable"

    if gt is None:
        correct = status in ("no_answer_file", "no_reference_submitted")
    else:
        correct = submitted is not None and submitted == gt

    reward = 1 if correct else 0
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "reward.txt").write_text(f"{reward}\n")
    details = {
        "reward": reward,
        "status": status,
        "raw_answer": raw[:500],
        "submitted_canonical": submitted,
        "ground_truth": gt_raw,
        "ground_truth_canonical": gt,
    }
    (out / "grading.json").write_text(json.dumps(details, indent=2) + "\n")
    print(json.dumps(details, indent=2))


if __name__ == "__main__":
    main()
