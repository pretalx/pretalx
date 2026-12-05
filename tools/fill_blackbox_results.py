"""Parse verbose black-box pytest output and populate result columns in CSVs.

Reads ``reports/minh_chung/02_blackbox_pytest_verbose.txt`` (produced by
``pytest -c pytest.ini Unit/blackbox --no-cov -n 4 -v -ra``), extracts the
actual status (``PASSED`` / ``XFAIL`` / ``FAILED``) and optional XFAIL reason
for every ``Uxxx-BB-nn`` test case, updates ``reports/blackbox/theo_lo/testcase/*.csv``
and updates ``reports/blackbox/merge_blackbox.py`` outputs.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERBOSE_LOG = ROOT / "reports" / "minh_chung" / "02_blackbox_pytest_verbose.txt"
THEO_LO_TC = ROOT / "reports" / "blackbox" / "theo_lo" / "testcase"
OUT_JSON = ROOT / "reports" / "minh_chung" / "blackbox_results_by_tc.json"

LINE_RE = re.compile(
    r"(?:\[gw\d+\]\s+\[\s*\d+%\]\s+)?"
    r"(PASSED|XFAIL|FAILED|ERROR|SKIPPED|XPASS)\s+"
    r"(\S+?)\s*$"
    r"|^(Unit/blackbox/\S+)\s+(PASSED|XFAIL|FAILED|ERROR|SKIPPED|XPASS)\b"
)
TC_CODE_RE = re.compile(r"(U\d{3})[-_](BB)[-_](\d{2})")
XFAIL_SUMMARY_RE = re.compile(r"^XFAIL\s+(\S+)\s+-\s+(.+)$")


def _read_text_auto(path: Path) -> str:
    raw = path.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16", errors="replace")
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig", errors="replace")
    return raw.decode("utf-8", errors="replace")


def parse_verbose_log(path: Path) -> dict[str, dict]:
    results: dict[str, dict] = {}
    xfail_reasons: dict[str, str] = {}
    text = _read_text_auto(path)

    for raw in text.splitlines():
        line = raw.strip()
        m_xf = XFAIL_SUMMARY_RE.match(line)
        if m_xf:
            nodeid, reason = m_xf.group(1), m_xf.group(2).strip()
            xfail_reasons[nodeid] = reason
            continue

        m = LINE_RE.search(line)
        if not m:
            continue
        if m.group(1):
            status, nodeid = m.group(1), m.group(2)
        else:
            nodeid, status = m.group(3), m.group(4)

        m_tc = TC_CODE_RE.search(nodeid)
        if not m_tc:
            continue
        ma_tc = f"{m_tc.group(1)}-{m_tc.group(2)}-{m_tc.group(3)}"
        results[ma_tc] = {
            "ma_tc": ma_tc,
            "nodeid": nodeid,
            "status": status,
        }

    for ma_tc, info in results.items():
        if info["status"] == "XFAIL":
            info["reason"] = xfail_reasons.get(info["nodeid"], "NGHI LỖI (xfail)")
        else:
            info["reason"] = ""
    return results


def update_csv_files(results: dict[str, dict]) -> tuple[int, Counter]:
    updated = 0
    counts = Counter()
    for csv_path in sorted(THEO_LO_TC.glob("*.csv")):
        with csv_path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)

        for col in ("ket_qua_thuc_te", "pass_fail"):
            if col not in fieldnames:
                fieldnames.append(col)

        for row in rows:
            ma_tc = (row.get("ma_tc") or "").strip()
            info = results.get(ma_tc)
            if info:
                st = info["status"]
                if st == "PASSED":
                    row["ket_qua_thuc_te"] = "Đúng như kết quả mong đợi"
                    row["pass_fail"] = "Pass"
                elif st == "XFAIL":
                    reason = info["reason"]
                    row["ket_qua_thuc_te"] = f"XFAIL ({reason})"
                    row["pass_fail"] = "XFAIL"
                else:
                    row["ket_qua_thuc_te"] = f"{st} ({info['nodeid']})"
                    row["pass_fail"] = st
                counts[row["pass_fail"]] += 1
                updated += 1
            else:
                row.setdefault("ket_qua_thuc_te", "")
                row.setdefault("pass_fail", "")
                counts["MISSING"] += 1

        with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    return updated, counts


def main() -> int:
    if not VERBOSE_LOG.is_file():
        print(f"Missing verbose log: {VERBOSE_LOG}", file=sys.stderr)
        return 1
    results = parse_verbose_log(VERBOSE_LOG)
    OUT_JSON.write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    updated, counts = update_csv_files(results)
    print(f"Parsed {len(results)} TC outcomes; updated {updated} rows -> {dict(counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
