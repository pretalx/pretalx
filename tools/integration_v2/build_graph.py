#!/usr/bin/env python3
"""Build module dependency graph, interface calls, and complexity summary for pretalx."""

from __future__ import annotations

import argparse
import ast
import csv
import json
from collections import defaultdict
from pathlib import Path

PRELIMINARY_METRICS = {
    "module_count": 466,
    "import_edge_count": 1753,
    "package_l2_count": 17,
    "package_edge_count": 86,
    "bidirectional_package_pair_count": 32,
    "modules_with_unit_v2_count": 175,
    "base_module_count": 12,
}

BASE_MODULE_THRESHOLD = 25


def path_to_module(py_path: Path, src_root: Path) -> tuple[str, str, str]:
    """Return (short_module, full_module, package_l2) for a .py file under src/pretalx."""
    rel = py_path.relative_to(src_root).with_suffix("")
    parts = list(rel.parts)
    if parts == ["__init__"]:
        return "__init__", "pretalx", "__init__"
    if parts[-1] == "__init__":
        short = ".".join(parts[:-1])
        return short, f"pretalx.{short}", parts[0]
    short = ".".join(parts)
    return short, f"pretalx.{short}", parts[0]


def discover_modules(src_root: Path) -> dict[str, dict]:
    """Discover all pretalx modules excluding migrations/ and tests/."""
    py_files = sorted(
        p
        for p in src_root.rglob("*.py")
        if "migrations" not in p.parts and "tests" not in p.parts
    )
    modules: dict[str, dict] = {}
    for py_path in py_files:
        short, full, pkg_l2 = path_to_module(py_path, src_root)
        if short == "__init__":
            pkg_parts = ["pretalx"]
        elif py_path.name == "__init__.py":
            pkg_parts = ["pretalx", *short.split(".")]
        else:
            pkg_parts = ["pretalx", *short.split(".")[:-1]]
        modules[short] = {
            "module": short,
            "full_module": full,
            "file_path": py_path.as_posix(),
            "path": py_path,
            "package_l2": pkg_l2,
            "pkg_parts": pkg_parts,
        }
    return modules


def load_unit_v2_map(unitv2_csv: Path) -> dict[str, list[str]]:
    """Map short module name -> sorted list of V2 unit IDs."""
    mapping: dict[str, list[str]] = defaultdict(list)
    with unitv2_csv.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            mod = row["module"].removeprefix("pretalx.")
            mapping[mod].append(row["unit_id"])
    return {k: sorted(v) for k, v in mapping.items()}


def resolve_exact(name: str, mod_set: set[str]) -> str | None:
    """Resolve dotted module name to short module name if it exists in mod_set."""
    if name == "pretalx":
        return "__init__" if "__init__" in mod_set else None
    if name.startswith("pretalx."):
        short = name[len("pretalx.") :]
        if short in mod_set:
            return short
    return None


def resolve_import_from_base(node: ast.ImportFrom, pkg_parts: list[str]) -> str:
    """Resolve the base module path of an ast.ImportFrom node."""
    if node.level > 0:
        up = node.level - 1
        base_parts = pkg_parts[: len(pkg_parts) - up] if up <= len(pkg_parts) else []
        extra = node.module.split(".") if node.module else []
        return ".".join([*base_parts, *extra])
    return node.module or ""


def extract_chain(expr: ast.AST) -> list[str] | None:
    """Extract dotted name chain from Name / Attribute AST expression."""
    if isinstance(expr, ast.Name):
        return [expr.id]
    if isinstance(expr, ast.Attribute):
        prefix = extract_chain(expr.value)
        if prefix is None:
            return None
        return [*prefix, expr.attr]
    return None


class ScopeCallVisitor(ast.NodeVisitor):
    """Scope-aware AST visitor collecting pretalx import edges and interface calls."""

    def __init__(self, source_mod: str, pkg_parts: list[str], mod_set: set[str]) -> None:
        self.source_mod = source_mod
        self.pkg_parts = pkg_parts
        self.mod_set = mod_set
        self.scope_stack: list[str] = []
        # Each env entry: {"names": dict[local_name, tuple], "dotted": list[tuple[str, str]]}
        self.env_stack: list[dict] = [{"names": {}, "dotted": []}]
        self.import_records: list[dict] = []
        self.call_records: list[dict] = []
        self._in_local_scope = False

    def current_caller(self) -> str:
        return ".".join(self.scope_stack) if self.scope_stack else "<module>"

    def _bind_import(self, node: ast.Import, target_env: dict, record_edge: bool) -> None:
        for alias in node.names:
            t = resolve_exact(alias.name, self.mod_set)
            if t and t != self.source_mod:
                if record_edge:
                    self.import_records.append(
                        {
                            "target_module": t,
                            "line": node.lineno,
                            "imported_name": alias.name,
                            "is_relative": False,
                            "is_local": self._in_local_scope,
                        }
                    )
                if alias.asname:
                    target_env["names"][alias.asname] = ("module", t, None, alias.name)
                else:
                    target_env["dotted"].append((alias.name, t))
                    if "." not in alias.name:
                        target_env["names"][alias.name] = ("module", t, None, alias.name)

    def _bind_import_from(
        self, node: ast.ImportFrom, target_env: dict, record_edge: bool
    ) -> None:
        base = resolve_import_from_base(node, self.pkg_parts)
        tb = resolve_exact(base, self.mod_set)
        is_rel = node.level > 0

        if tb and tb != self.source_mod and record_edge:
            # Record base-level imports (including symbols imported from tb)
            syms = [a.name for a in node.names]
            for sym in syms:
                sub = f"{base}.{sym}" if base and sym != "*" else base
                ts = resolve_exact(sub, self.mod_set)
                if not (ts and ts != self.source_mod):
                    self.import_records.append(
                        {
                            "target_module": tb,
                            "line": node.lineno,
                            "imported_name": sym,
                            "is_relative": is_rel,
                            "is_local": self._in_local_scope,
                        }
                    )
            # Ensure base edge exists even if all aliases resolved to submodules
            if not any(
                not (
                    resolve_exact(
                        f"{base}.{a.name}" if base and a.name != "*" else base,
                        self.mod_set,
                    )
                )
                for a in node.names
            ):
                self.import_records.append(
                    {
                        "target_module": tb,
                        "line": node.lineno,
                        "imported_name": base.split(".")[-1] if base else "*",
                        "is_relative": is_rel,
                        "is_local": self._in_local_scope,
                    }
                )

        for alias in node.names:
            if alias.name == "*":
                continue
            sub = f"{base}.{alias.name}" if base else alias.name
            ts = resolve_exact(sub, self.mod_set)
            local_name = alias.asname or alias.name
            if ts and ts != self.source_mod:
                if record_edge:
                    self.import_records.append(
                        {
                            "target_module": ts,
                            "line": node.lineno,
                            "imported_name": alias.name,
                            "is_relative": is_rel,
                            "is_local": self._in_local_scope,
                        }
                    )
                target_env["names"][local_name] = ("module", ts, None, alias.name)
            elif tb and tb != self.source_mod:
                target_env["names"][local_name] = ("symbol", tb, alias.name, alias.name)

    def _prepopulate_module_env(self, module_node: ast.Module) -> None:
        """Bind module-level imports (outside defs/classes) so forward refs resolve."""
        stack = list(module_node.body)
        while stack:
            stmt = stack.pop(0)
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            if isinstance(stmt, ast.Import):
                self._bind_import(stmt, self.env_stack[0], record_edge=False)
            elif isinstance(stmt, ast.ImportFrom):
                self._bind_import_from(stmt, self.env_stack[0], record_edge=False)
            else:
                for child in ast.iter_child_nodes(stmt):
                    if not isinstance(
                        child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
                    ):
                        stack.append(child)

    def visit_Module(self, node: ast.Module) -> None:
        self._prepopulate_module_env(node)
        self.generic_visit(node)

    def visit_Import(self, node: ast.Import) -> None:
        self._bind_import(node, self.env_stack[-1], record_edge=True)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        self._bind_import_from(node, self.env_stack[-1], record_edge=True)

    def _resolve_chain(self, chain: list[str]) -> tuple[str, str, str] | None:
        """Resolve a dotted call/decorator chain against env_stack (innermost first).

        Returns (target_module, target_symbol, imported_name) or None.
        """
        head = chain[0]
        full_chain = ".".join(chain)
        for env in reversed(self.env_stack):
            if head in env["names"]:
                kind, target_mod, orig_sym, imported_name = env["names"][head]
                if kind == "symbol":
                    rest = chain[1:]
                    target_sym = (
                        f"{orig_sym}.{'.'.join(rest)}" if rest else orig_sym
                    )
                    return target_mod, target_sym, imported_name
                if kind == "module" and len(chain) >= 2:
                    return target_mod, ".".join(chain[1:]), imported_name

            # Match longest dotted prefix in current scope
            best_match: tuple[str, str] | None = None
            for prefix, target_mod in env["dotted"]:
                if full_chain.startswith(prefix + "."):
                    if best_match is None or len(prefix) > len(best_match[0]):
                        best_match = (prefix, target_mod)
            if best_match is not None:
                prefix, target_mod = best_match
                rest_sym = full_chain[len(prefix) + 1 :]
                return target_mod, rest_sym, prefix
        return None

    def _record_target(
        self, expr: ast.AST, call_kind: str, line: int, col: int
    ) -> None:
        chain = extract_chain(expr)
        if not chain:
            return
        resolved = self._resolve_chain(chain)
        if resolved is None:
            return
        target_mod, target_sym, imported_name = resolved
        if target_mod == self.source_mod:
            return
        self.call_records.append(
            {
                "source_module": self.source_mod,
                "caller_qualname": self.current_caller(),
                "target_module": target_mod,
                "target_symbol": target_sym,
                "imported_name": imported_name,
                "line": line,
                "col": col,
                "call_kind": call_kind,
                "call_expr": ".".join(chain),
            }
        )

    def visit_Call(self, node: ast.Call) -> None:
        self._record_target(node.func, "call", node.lineno, node.col_offset)
        self.generic_visit(node)

    def _visit_decorators(self, decorator_list: list[ast.expr]) -> None:
        for dec in decorator_list:
            if isinstance(dec, ast.Call):
                self.visit(dec)
            else:
                self._record_target(dec, "decorator", dec.lineno, dec.col_offset)
                self.visit(dec)

    def _visit_def(
        self,
        node: ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef,
        is_class: bool = False,
    ) -> None:
        self._visit_decorators(node.decorator_list)
        if is_class:
            assert isinstance(node, ast.ClassDef)
            for base in node.bases:
                self.visit(base)
            for kw in node.keywords:
                self.visit(kw)
        else:
            assert isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            for arg_default in [*node.args.defaults, *node.args.kw_defaults]:
                if arg_default is not None:
                    self.visit(arg_default)

        prev_local = self._in_local_scope
        self._in_local_scope = True
        self.scope_stack.append(node.name)
        self.env_stack.append({"names": {}, "dotted": []})
        for stmt in node.body:
            self.visit(stmt)
        self.env_stack.pop()
        self.scope_stack.pop()
        self._in_local_scope = prev_local

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._visit_def(node, is_class=False)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._visit_def(node, is_class=False)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self._visit_def(node, is_class=True)


def analyze_project(
    src_root: Path, unitv2_csv: Path
) -> tuple[list[dict], list[dict], list[dict], dict]:
    """Run AST analysis over pretalx and return rows for CSVs and summary.json."""
    modules = discover_modules(src_root)
    mod_set = set(modules)
    unit_v2_map = load_unit_v2_map(unitv2_csv)

    edge_agg: dict[tuple[str, str], dict] = {}
    all_calls: list[dict] = []
    seen_calls: set[tuple] = set()

    for mod_name in sorted(modules):
        info = modules[mod_name]
        source_text = info["path"].read_text(encoding="utf-8")
        tree = ast.parse(source_text, filename=info["file_path"])
        visitor = ScopeCallVisitor(mod_name, info["pkg_parts"], mod_set)
        visitor.visit(tree)

        for rec in visitor.import_records:
            key = (mod_name, rec["target_module"])
            if key not in edge_agg:
                edge_agg[key] = {
                    "source_module": mod_name,
                    "target_module": rec["target_module"],
                    "source_pkg": info["package_l2"],
                    "target_pkg": modules[rec["target_module"]]["package_l2"],
                    "import_count": 0,
                    "lines": set(),
                    "names": set(),
                    "is_relative": False,
                    "has_local_import": False,
                }
            agg = edge_agg[key]
            agg["import_count"] += 1
            agg["lines"].add(rec["line"])
            agg["names"].add(rec["imported_name"])
            agg["is_relative"] = agg["is_relative"] or rec["is_relative"]
            agg["has_local_import"] = agg["has_local_import"] or rec["is_local"]

        for c in visitor.call_records:
            dedup_key = (
                c["source_module"],
                c["caller_qualname"],
                c["target_module"],
                c["target_symbol"],
                c["line"],
                c["col"],
                c["call_kind"],
            )
            if dedup_key not in seen_calls:
                seen_calls.add(dedup_key)
                all_calls.append(c)

    in_deg: dict[str, int] = defaultdict(int)
    out_deg: dict[str, int] = defaultdict(int)
    for src, tgt in edge_agg:
        out_deg[src] += 1
        in_deg[tgt] += 1

    base_mods = {m for m in modules if in_deg[m] >= BASE_MODULE_THRESHOLD}

    call_count_by_edge: dict[tuple[str, str], int] = defaultdict(int)
    for c in all_calls:
        call_count_by_edge[(c["source_module"], c["target_module"])] += 1

    module_rows: list[dict] = []
    for mod_name in sorted(modules):
        info = modules[mod_name]
        v2_ids = unit_v2_map.get(mod_name, [])
        module_rows.append(
            {
                "module": mod_name,
                "full_module": info["full_module"],
                "file_path": info["file_path"],
                "package_l2": info["package_l2"],
                "in_degree": in_deg[mod_name],
                "out_degree": out_deg[mod_name],
                "is_base_module": mod_name in base_mods,
                "has_unit_v2": bool(v2_ids),
                "unit_v2_count": len(v2_ids),
                "unit_v2_ids": ";".join(v2_ids),
            }
        )

    edge_rows: list[dict] = []
    for src, tgt in sorted(edge_agg):
        agg = edge_agg[(src, tgt)]
        edge_rows.append(
            {
                "source_module": src,
                "target_module": tgt,
                "source_pkg": agg["source_pkg"],
                "target_pkg": agg["target_pkg"],
                "import_count": agg["import_count"],
                "import_lines": ";".join(str(x) for x in sorted(agg["lines"])),
                "imported_names": ";".join(sorted(agg["names"])),
                "is_relative": agg["is_relative"],
                "has_local_import": agg["has_local_import"],
                "target_is_base": tgt in base_mods,
                "call_count": call_count_by_edge[(src, tgt)],
            }
        )

    all_calls.sort(
        key=lambda c: (
            c["source_module"],
            c["line"],
            c["col"],
            c["target_module"],
            c["target_symbol"],
            c["call_kind"],
        )
    )
    call_rows = [
        {
            **c,
            "target_is_base": c["target_module"] in base_mods,
        }
        for c in all_calls
    ]

    pkg_set = {info["package_l2"] for info in modules.values()}
    pkg_edges = {
        (r["source_pkg"], r["target_pkg"])
        for r in edge_rows
        if r["source_pkg"] != r["target_pkg"]
    }
    bidir_pkg_pairs = sorted(
        {
            (min(a, b), max(a, b))
            for a, b in pkg_edges
            if (b, a) in pkg_edges
        }
    )

    base_module_details = sorted(
        [
            {
                "module": m,
                "in_degree": in_deg[m],
                "out_degree": out_deg[m],
                "package_l2": modules[m]["package_l2"],
            }
            for m in base_mods
        ],
        key=lambda x: (-x["in_degree"], x["module"]),
    )

    measured = {
        "module_count": len(module_rows),
        "import_edge_count": len(edge_rows),
        "package_l2_count": len(pkg_set),
        "package_edge_count": len(pkg_edges),
        "bidirectional_package_pair_count": len(bidir_pkg_pairs),
        "modules_with_unit_v2_count": sum(1 for r in module_rows if r["has_unit_v2"]),
        "base_module_count": len(base_mods),
        "interface_call_count": len(call_rows),
        "edges_with_calls_count": sum(1 for r in edge_rows if r["call_count"] > 0),
    }

    preliminary_check = {
        k: {
            "expected": exp,
            "measured": measured[k],
            "match": measured[k] == exp,
        }
        for k, exp in PRELIMINARY_METRICS.items()
    }

    summary = {
        "scope": {
            "source_root": src_root.as_posix(),
            "excluded_dirs": ["migrations", "tests"],
            "base_module_in_degree_threshold": BASE_MODULE_THRESHOLD,
            "unit_v2_source": unitv2_csv.as_posix(),
        },
        "metrics": measured,
        "preliminary_check": preliminary_check,
        "packages_l2": sorted(pkg_set),
        "bidirectional_package_pairs": [
            {"pkg_a": a, "pkg_b": b} for a, b in bidir_pkg_pairs
        ],
        "base_modules": base_module_details,
        "base_module_policy": (
            "Các module nền (được từ 25 module khác import trở lên) được xử lý như tầng dưới cùng, "
            "có sẵn thật khi chạy kiểm thử tích hợp cùng CSDL test của Django; không đưa vào cây cụm tích hợp."
        ),
        "ast_limitations": [
            "Phân tích AST tĩnh bỏ sót phụ thuộc gián tiếp như tín hiệu Django (signal dispatch động), import_string và cơ chế plugin.",
            "Các lời gọi qua thuộc tính động trên biến/tham số kiểu không xác định tĩnh không được nối thành cạnh import trực tiếp.",
            "Chỉ tích hợp các phụ thuộc import trực tiếp giữa các module trong src/pretalx/.",
        ],
    }

    return module_rows, edge_rows, call_rows, summary


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--src-root", type=Path, default=Path("src/pretalx"))
    parser.add_argument(
        "--unitv2-csv", type=Path, default=Path("reports/unitv2/unitv2_400.csv")
    )
    parser.add_argument("--out-dir", type=Path, default=Path("integration_v2"))
    args = parser.parse_args()

    module_rows, edge_rows, call_rows, summary = analyze_project(
        args.src_root, args.unitv2_csv
    )

    graph_dir = args.out_dir / "do_thi"
    write_csv(
        graph_dir / "modules.csv",
        [
            "module",
            "full_module",
            "file_path",
            "package_l2",
            "in_degree",
            "out_degree",
            "is_base_module",
            "has_unit_v2",
            "unit_v2_count",
            "unit_v2_ids",
        ],
        module_rows,
    )
    write_csv(
        graph_dir / "canh_import.csv",
        [
            "source_module",
            "target_module",
            "source_pkg",
            "target_pkg",
            "import_count",
            "import_lines",
            "imported_names",
            "is_relative",
            "has_local_import",
            "target_is_base",
            "call_count",
        ],
        edge_rows,
    )
    write_csv(
        graph_dir / "loi_goi_cho_noi.csv",
        [
            "source_module",
            "caller_qualname",
            "target_module",
            "target_symbol",
            "imported_name",
            "line",
            "col",
            "call_kind",
            "call_expr",
            "target_is_base",
        ],
        call_rows,
    )

    args.out_dir.mkdir(parents=True, exist_ok=True)
    summary_path = args.out_dir / "summary.json"
    if summary_path.exists():
        existing = json.loads(summary_path.read_text(encoding="utf-8"))
        if "cluster_selection" in existing:
            summary["cluster_selection"] = existing["cluster_selection"]
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    m = summary["metrics"]
    print(
        f"Built graph: {m['module_count']} modules, {m['import_edge_count']} edges, "
        f"{m['package_l2_count']} packages, {m['package_edge_count']} pkg edges "
        f"({m['bidirectional_package_pair_count']} bidir), {m['modules_with_unit_v2_count']} v2 modules, "
        f"{m['base_module_count']} base modules, {m['interface_call_count']} interface calls."
    )


if __name__ == "__main__":
    main()
