"""Chọn 400 unit (bản v2) theo định nghĩa unit và độ đo C2 của giáo trình.

Căn cứ (Giáo trình Kiểm thử phần mềm):
  - Mục 1.6: unit là "hàm hoặc phương thức của một lớp, có thể được gọi từ
    ngoài", là "đơn thể … thực thi một cách độc lập".
  - Mục 10.2.3: khi kiểm thử đơn vị, các hàm được gọi thay bằng hàm giả (stub)
    để kiểm thử unit "một cách độc lập".
  - Mục 6.3: C2 đo trên các điểm quyết định của đồ thị dòng điều khiển (CFG);
    trang 162: số đường đi = số đỉnh quyết định + 1 = V(G).

Năm tiêu chí:
  1. Phạm vi: hàm khai báo trực tiếp ở cấp module và phương thức khai báo trực
     tiếp trong lớp (kể cả lớp lồng trong lớp). Hàm lồng trong hàm là một phần
     của hàm cha. Bỏ tên private (một dấu ``_``) ở bất kỳ cấp nào của tên đầy
     đủ; giữ tên đặc biệt ``__dunder__``.
  2. Có ít nhất một điểm quyết định trên CFG: V(G) >= 2, tính bằng
     ``tools/whitebox/wb_cfg.py`` (không dùng CC của Radon). Dòng bị cấu hình
     coverage loại trừ (``noqa``, ``pragma: no cover``) không được tính; chỉ
     khi đó unit mới mất điểm quyết định.
  3. Thực thi độc lập: driver gọi được trực tiếp (import theo đường dẫn
     module) và mọi lời gọi ra ngoài unit đều xác định được đối tượng để thay
     bằng hàm/đối tượng giả. Từng lời gọi được phân loại và ghi ra cho từng unit.
  4. Lấy mẫu phân tầng theo V(G), có seed cố định.
  5. Script này được commit trước dữ liệu nó sinh ra; tệp JSON ghi tiêu chí,
     số lượng sau mỗi bước lọc và số lượng mỗi tầng.

Phạm vi thư mục/tệp dùng lại đúng quy ước của ``tools/count_testable_units.py``
(đọc các hằng số bằng ``ast`` để không cần cài Radon).

Chạy từ thư mục gốc repo:

    .venv\\Scripts\\python.exe tools\\select_units_v2.py

Kết quả: ``reports/unitv2/unitv2_400.csv``, ``unitv2_candidates.csv``,
``unitv2_400_summary.json``.
"""

from __future__ import annotations

import argparse
import ast
import builtins
import csv
import json
import random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "whitebox"))

from wb_cfg import build, coverage_parser  # noqa: E402
from wb_units import Unit, parse_file  # noqa: E402

SOURCE = ROOT / "src" / "pretalx"
OUT_DIR = ROOT / "reports" / "unitv2"
SEED = 20261202  # cùng seed với lần chọn mẫu đầu (tools/select_branch_units.py)
SAMPLE_SIZE = 400
# Tầng theo V(G): (tên, V(G) nhỏ nhất, V(G) lớn nhất, chỉ tiêu)
STRATA = (
    ("V(G) 2", 2, 2, 200),
    ("V(G) 3-4", 3, 4, 100),
    ("V(G) 5+", 5, 10**9, 100),
)
# Tỷ lệ 50/25/25 giữ như thiết kế mẫu ban đầu (tools/select_branch_units.py),
# để unit nhiều điểm quyết định có đủ đại diện cho kiểm thử C2.
BUILTINS = set(dir(builtins))
DB_MODULES = ("django.db",)
DECISIONS = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Match)


# --------------------------------------------------------------- scope rules
def scope_rules():
    """EXCLUDED_* constants of tools/count_testable_units.py, read with ast."""
    tree = ast.parse((ROOT / "tools" / "count_testable_units.py").read_text(encoding="utf-8"))
    rules = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in ("EXCLUDED_DIRS", "EXCLUDED_FILES"):
                rules[name] = ast.literal_eval(node.value)
            elif name == "EXCLUDED_PATH_SUFFIXES":
                rules[name] = {Path(elt.args[0].value) for elt in node.value.elts}
    return rules


def in_scope(path, rules):
    relative = path.relative_to(SOURCE)
    if any(part in rules["EXCLUDED_DIRS"] for part in relative.parts):
        return False
    if path.name in rules["EXCLUDED_FILES"] or path.name.startswith(("settings", "test_settings")):
        return False
    return not any(relative.as_posix().endswith(s.as_posix()) for s in rules["EXCLUDED_PATH_SUFFIXES"])


# ------------------------------------------------------------ 1. definitions
def is_private(name):
    return name.startswith("_") and not (name.startswith("__") and name.endswith("__"))


def definitions(tree):
    """(qualified name, kind, node, class names) for directly declared units."""

    def walk(body, classes):
        for node in body:
            if isinstance(node, ast.ClassDef):
                yield from walk(node.body, classes + [node.name])
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                kind = "method" if classes else "function"
                yield ".".join(classes + [node.name]), kind, node, classes

    yield from walk(tree.body, [])


# ------------------------------------------------- 3. dependency classification
class ModuleNames:
    """Where each top-level name of a module comes from."""

    def __init__(self, tree, module):
        self.imports = {}  # local name -> source module
        self.defined = set()  # module-level def/class/assignment names
        self.module = module
        for node in tree.body:
            self._collect(node)

    def _collect(self, node):
        if isinstance(node, ast.Import):
            for alias in node.names:
                self.imports[(alias.asname or alias.name).split(".")[0]] = alias.name
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                parts = self.module.split(".")[: -node.level]
                base = ".".join(parts + ([node.module] if node.module else []))
            for alias in node.names:
                self.imports[alias.asname or alias.name] = f"{base}.{alias.name}"
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            self.defined.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for sub in ast.walk(target):
                    if isinstance(sub, ast.Name):
                        self.defined.add(sub.id)
        elif isinstance(node, (ast.If, ast.Try)):
            for child in ast.iter_child_nodes(node):
                if isinstance(child, ast.stmt):
                    self._collect(child)
            for handler in getattr(node, "handlers", []):
                for child in handler.body:
                    self._collect(child)


def local_names(unit_node):
    """Parameters and names bound inside the unit (incl. nested defs, imports)."""
    params, bound = set(), set()
    args = unit_node.args
    for arg in args.posonlyargs + args.args + args.kwonlyargs:
        params.add(arg.arg)
    for arg in (args.vararg, args.kwarg):
        if arg is not None:
            params.add(arg.arg)
    local_imports = {}
    for node in ast.walk(unit_node):
        if node is unit_node:
            continue
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(node.name)
            if not isinstance(node, ast.ClassDef):
                for arg in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
                    bound.add(arg.arg)
        elif isinstance(node, ast.Lambda):
            for arg in node.args.args:
                bound.add(arg.arg)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            bound.add(node.id)
        elif isinstance(node, ast.arg):
            bound.add(node.arg)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            bound.add(node.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                local_imports[(alias.asname or alias.name).split(".")[0]] = alias.name
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                local_imports[alias.asname or alias.name] = f"{node.module}.{alias.name}"
    return params, bound - params, local_imports


CATEGORIES = {
    "pretalx": "hàm/lớp khác của pretalx (thay bằng stub)",
    "same_module": "hàm/lớp/biến cùng module (thay bằng stub)",
    "self": "phương thức/thuộc tính của self/cls (đối tượng giả)",
    "super": "phương thức lớp cha qua super() (thay bằng stub)",
    "param": "gọi trên tham số đầu vào (driver truyền đối tượng giả)",
    "db": "truy cập CSDL qua ORM/transaction (thay bằng stub)",
    "library": "thư viện chuẩn/thư viện ngoài/hàm dựng sẵn",
    "internal": "hàm/biến cục bộ định nghĩa trong unit",
    "unknown": "không xác định được đối tượng cần thay",
}


def call_text(node):
    try:
        text = ast.unparse(node.func)
    except Exception:  # pragma: no cover - ast.unparse handles all valid code
        text = "?"
    return text if len(text) <= 60 else text[:59] + "…"


def root_of(expr):
    """Leftmost element of an attribute/call/subscript chain and the attrs."""
    attrs = []
    while True:
        if isinstance(expr, ast.Attribute):
            attrs.append(expr.attr)
            expr = expr.value
        elif isinstance(expr, ast.Call):
            expr = expr.func
        elif isinstance(expr, ast.Subscript):
            expr = expr.value
        else:
            return expr, list(reversed(attrs))


def classify_call(call, names, params, bound, local_imports, is_method):
    root, attrs = root_of(call.func)
    if isinstance(root, ast.Constant):
        return "library"  # "…".format(), b"…".join()
    if isinstance(root, (ast.JoinedStr, ast.List, ast.Tuple, ast.Dict, ast.Set,
                         ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp,
                         ast.BinOp, ast.BoolOp, ast.IfExp)):
        return "internal"  # method of a value built inside the unit
    if not isinstance(root, ast.Name):
        return "unknown"
    name = root.id
    if name == "super":
        return "super"
    if is_method and name in ("self", "cls"):
        return "self"
    if name in params:
        return "param"
    if name in local_imports:
        source = local_imports[name]
    elif name in bound:
        return "internal"
    elif name in names.imports:
        source = names.imports[name]
    elif name in names.defined:
        return "db" if "objects" in attrs else "same_module"
    elif name in BUILTINS:
        return "library"
    else:
        return "unknown"
    if source.startswith(DB_MODULES):
        return "db"
    if source.startswith("pretalx"):
        return "db" if "objects" in attrs else "pretalx"
    return "library"


def dependencies(unit_node, names, is_method):
    params, bound, local_imports = local_names(unit_node)
    found = {key: [] for key in CATEGORIES}
    for node in ast.walk(unit_node):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "super":
                continue  # super() itself; its method call is recorded below
            category = classify_call(node, names, params, bound, local_imports, is_method)
            text = call_text(node)
            if text not in found[category]:
                found[category].append(text)
    for decorator in unit_node.decorator_list:
        text = ast.unparse(decorator)
        if "transaction" in text and text not in found["db"]:
            found["db"].append(f"@{text}")
    return found


def driver_text(module, qualname, kind, node):
    if kind == "function":
        return f"from {module} import {qualname}; {qualname}(...)"
    owner, method = qualname.rsplit(".", 1)
    top = owner.split(".")[0]
    is_static = any(
        isinstance(d, ast.Name) and d.id in ("staticmethod", "classmethod") for d in node.decorator_list
    )
    call = f"{owner}.{method}(...)" if is_static else f"{owner}.{method}(self_gia, ...)"
    return f"from {module} import {top}; {call}"


def independence_note(found):
    parts = []
    for key in ("pretalx", "same_module", "db", "super", "self", "param"):
        if found[key]:
            items = ", ".join(found[key][:6]) + (f", … (+{len(found[key]) - 6})" if len(found[key]) > 6 else "")
            parts.append(f"{CATEGORIES[key]}: {items}")
    if not parts:
        return "Không phụ thuộc unit khác của pretalx; chỉ gọi thư viện/hàm dựng sẵn."
    return " | ".join(parts)


# ------------------------------------------------------------------ pipeline
def collect():
    rules = scope_rules()
    funnel = Counter()
    rejected = Counter()
    candidates = []
    for path in sorted(SOURCE.rglob("*.py")):
        if not in_scope(path, rules):
            continue
        rel = path.relative_to(ROOT).as_posix()
        module = ".".join(path.relative_to(SOURCE.parent).with_suffix("").parts)
        if module.endswith(".__init__"):
            module = module[: -len(".__init__")]
        _, tree = parse_file(path)
        names = ModuleNames(tree, module)
        parser = coverage_parser(path)
        for qualname, kind, node, classes in definitions(tree):
            funnel["0. hàm/phương thức trong phạm vi"] += 1
            if any(is_private(part) for part in qualname.split(".")):
                rejected["1. tên private"] += 1
                continue
            funnel["1. gọi được từ ngoài (không private)"] += 1
            if node.lineno in parser.excluded:
                rejected["2a. cả hàm bị cấu hình coverage loại trừ"] += 1
                continue
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            unit = Unit(
                uid="", name=qualname, source_file=rel, csv_start=node.lineno,
                csv_end=node.end_lineno, cc=0, node=node, start=start,
                def_line=node.lineno, end=node.end_lineno,
            )
            cfg = build(unit)
            if cfg["vg"] < 2:
                has_excluded_decision = any(
                    isinstance(n, DECISIONS) and n.lineno in parser.excluded for n in ast.walk(node)
                )
                key = ("2b. điểm quyết định đều bị cấu hình coverage loại trừ"
                       if has_excluded_decision else "2c. không có điểm quyết định (V(G) = 1)")
                rejected[key] += 1
                continue
            funnel["2. có điểm quyết định trên CFG (V(G) >= 2)"] += 1
            found = dependencies(node, names, kind == "method")
            if found["unknown"]:
                rejected["3. có lời gọi không xác định được đối tượng cần thay"] += 1
                continue
            funnel["3. thực thi độc lập được (mọi phụ thuộc thay được)"] += 1
            candidates.append(
                {
                    "unit_type": kind,
                    "qualified_name": qualname,
                    "module": module,
                    "source_file": rel,
                    "line_start": start,
                    "line_end": node.end_lineno,
                    "signature": f"{node.name}({ast.unparse(node.args)})",
                    "V(G)": cfg["vg"],
                    "decision_lines": ",".join(map(str, cfg["branch_lines"])),
                    "driver": driver_text(module, qualname, kind, node),
                    "stub_count": sum(len(found[k]) for k in ("pretalx", "same_module", "db", "super")),
                    "needs_db_stub": "Có" if found["db"] else "Không",
                    "dependencies": independence_note(found),
                }
            )
    return candidates, funnel, rejected


def stratum_of(vg):
    for name, lo, hi, _quota in STRATA:
        if lo <= vg <= hi:
            return name
    raise ValueError(vg)


def sample(candidates, seed):
    rng = random.Random(seed)
    by_stratum = {name: [] for name, *_ in STRATA}
    for c in candidates:
        c["stratum"] = stratum_of(c["V(G)"])
        by_stratum[c["stratum"]].append(c)
    quotas = {name: quota for name, _lo, _hi, quota in STRATA}
    # a stratum smaller than its quota is taken whole; the rest of its quota
    # moves to the next lower stratum (shortfall rule recorded in the summary)
    order = [name for name, *_ in STRATA][::-1]
    carry = 0
    for name in order:
        quotas[name] += carry
        carry = max(0, quotas[name] - len(by_stratum[name]))
        quotas[name] -= carry
    if carry:
        raise SystemExit(f"Không đủ ứng viên: thiếu {carry} unit")
    selected = []
    for name, *_ in STRATA:
        pool = sorted(by_stratum[name], key=lambda c: (c["source_file"], c["line_start"], c["qualified_name"]))
        selected += rng.sample(pool, quotas[name])
    selected.sort(key=lambda c: (-c["V(G)"], c["source_file"], c["line_start"], c["qualified_name"]))
    return selected, {name: len(by_stratum[name]) for name in by_stratum}, quotas


FIELDS = ["unit_id", "unit_type", "qualified_name", "module", "source_file", "line_start",
          "line_end", "signature", "V(G)", "stratum", "decision_lines", "driver",
          "stub_count", "needs_db_stub", "dependencies"]


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    candidates, funnel, rejected = collect()
    selected, pool_sizes, quotas = sample(candidates, args.seed)
    for index, unit in enumerate(selected, 1):
        unit["unit_id"] = f"V2-{index:03d}"
    candidates.sort(key=lambda c: (c["source_file"], c["line_start"], c["qualified_name"]))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUT_DIR / "unitv2_400.csv", selected, FIELDS)
    write_csv(OUT_DIR / "unitv2_candidates.csv", candidates, [f for f in FIELDS if f != "unit_id"])
    total = funnel["0. hàm/phương thức trong phạm vi"]
    summary = {
        "tool": "tools/select_units_v2.py",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "src/pretalx (phạm vi theo tools/count_testable_units.py)",
        "criteria": {
            "1_scope": "Hàm cấp module và phương thức khai báo trực tiếp trong lớp; bỏ tên private "
                       "(một dấu _) ở mọi cấp; giữ __dunder__. Giáo trình mục 1.6.",
            "2_decision": "V(G) >= 2 trên CFG của tools/whitebox/wb_cfg.py, sau khi áp cấu hình loại trừ "
                          "của coverage.py. Không dùng Radon. Giáo trình mục 6.3, trang 162.",
            "3_independent": "Driver import và gọi trực tiếp; mọi lời gọi ra ngoài unit đều xác định được "
                             "đối tượng để thay bằng stub/đối tượng giả. Giáo trình mục 1.6, 10.2.3.",
            "4_sampling": "Lấy mẫu ngẫu nhiên phân tầng theo V(G), seed cố định.",
            "5_provenance": "Script được commit trước dữ liệu; JSON này ghi lại từng bước lọc.",
        },
        "funnel": dict(funnel),
        "rejected": dict(rejected),
        "candidates": len(candidates),
        "strata": [
            {"name": name, "vg_min": lo, "vg_max": hi if hi < 10**9 else None,
             "planned_quota": quota, "pool": pool_sizes[name], "selected": quotas[name]}
            for name, lo, hi, quota in STRATA
        ],
        "shortfall_rule": "Tầng nào ít ứng viên hơn chỉ tiêu thì lấy hết, phần thiếu chuyển sang tầng V(G) thấp hơn kế tiếp.",
        "seed": args.seed,
        "sample_size": len(selected),
        "sample_ratio": {
            "of_all_functions_methods": f"{len(selected)}/{total} = {100 * len(selected) / total:.1f}%",
            "of_candidates": f"{len(selected)}/{len(candidates)} = {100 * len(selected) / len(candidates):.1f}%",
        },
        "selected_by_type": dict(Counter(u["unit_type"] for u in selected)),
        "selected_needing_db_stub": sum(u["needs_db_stub"] == "Có" for u in selected),
        "dependency_categories": CATEGORIES,
    }
    (OUT_DIR / "unitv2_400_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: summary[k] for k in ("funnel", "rejected", "candidates", "strata",
                                                "sample_ratio", "selected_by_type",
                                                "selected_needing_db_stub")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
