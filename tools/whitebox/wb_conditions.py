"""Static map from bytecode conditional jumps to source-level conditions.

coverage.py measures branches as jumps *between lines*, so decisions that stay
on one line or inside one expression (``return a and b and c``,
``x if c else y``, ``[i for i in xs if c]``) are invisible to it.  CPython
compiles each of them to a conditional jump instruction, so every condition
can be observed at the bytecode level.

For each unit this module lists its *conditions*: every expression that is
tested by a conditional jump (each operand of ``and``/``or``, the test of
``if``/``while``/ternary/``assert``, comprehension filters, ``except``
matching) plus every ``for`` loop.  Each condition has two outcomes, so a unit
with ``n`` conditions has ``2n`` condition outcomes to cover.
"""

import ast
import dis
from dataclasses import dataclass
from functools import lru_cache

JUMPS = {
    "POP_JUMP_IF_FALSE",
    "POP_JUMP_IF_TRUE",
    "POP_JUMP_IF_NONE",
    "POP_JUMP_IF_NOT_NONE",
}


@dataclass(frozen=True)
class Condition:
    key: str  # stable id inside the unit, e.g. "L42:8"
    line: int
    text: str  # source text of the condition
    kind: str  # and/or operand, if, while, ternary, filter, for, except, ...
    outcomes: tuple  # ("Đúng", "Sai") or ("lặp", "thoát")


@dataclass(frozen=True)
class Jump:
    offset: int
    fallthrough: int  # offset reached when the jump is NOT taken
    opname: str
    condition: Condition
    invert_none: bool  # for POP_JUMP_IF_[NOT_]NONE on ``x is not None``


def _span(node):
    return (node.lineno, node.end_lineno, node.col_offset, node.end_col_offset)


def _strip_not(node):
    while isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        node = node.operand
    return node


def _flatten(node):
    """Leaf conditions of a test expression (``and``/``or``/``not`` removed)."""
    node = _strip_not(node)
    if isinstance(node, ast.BoolOp):
        out = []
        for value in node.values:
            out.extend(_flatten(value))
        return out
    return [node]


class UnitConditions:
    """Conditions and jump table for one unit (one function node)."""

    def __init__(self, source, unit_node):
        self.source = source
        self.unit_node = unit_node
        self.by_span = {}
        self.kind_of = {}
        for node in ast.walk(unit_node):
            if isinstance(node, (ast.expr, ast.ExceptHandler, ast.pattern)):
                self.by_span.setdefault(_span(node), node)
        self._classify()

    # which syntactic role does each tested expression play?
    def _classify(self):
        for node in ast.walk(self.unit_node):
            if isinstance(node, ast.BoolOp):
                name = "and" if isinstance(node.op, ast.And) else "or"
                for value in node.values:
                    self.kind_of.setdefault(id(_strip_not(value)), f"toán hạng {name}")
            elif isinstance(node, ast.If):
                for leaf in _flatten(node.test):
                    self.kind_of.setdefault(id(leaf), "if")
            elif isinstance(node, ast.While):
                for leaf in _flatten(node.test):
                    self.kind_of.setdefault(id(leaf), "while")
            elif isinstance(node, ast.IfExp):
                for leaf in _flatten(node.test):
                    self.kind_of.setdefault(id(leaf), "biểu thức ba ngôi")
            elif isinstance(node, ast.Assert):
                for leaf in _flatten(node.test):
                    self.kind_of.setdefault(id(leaf), "assert")
            elif isinstance(node, ast.match_case):
                self.kind_of.setdefault(id(node.pattern), "case")
                if isinstance(node.pattern, ast.MatchValue):
                    self.kind_of.setdefault(id(node.pattern.value), "case")
            elif isinstance(node, ast.comprehension):
                for cond in node.ifs:
                    for leaf in _flatten(cond):
                        self.kind_of.setdefault(id(leaf), "lọc comprehension")

    def _text(self, node):
        text = ast.get_source_segment(self.source, node) or ast.unparse(node)
        return " ".join(text.split())

    def _condition(self, node, kind=None, outcomes=("Đúng", "Sai")):
        kind = kind or self.kind_of.get(id(node), "điều kiện")
        if kind == "case":
            outcomes = ("khớp", "không khớp")
        return Condition(
            key=f"L{node.lineno}:{node.col_offset}",
            line=node.lineno,
            text=self._text(node),
            kind=kind,
            outcomes=outcomes,
        )

    def _comprehension_with_elt(self, span):
        for node in ast.walk(self.unit_node):
            if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp)):
                if _span(node.elt) == span:
                    return node
            elif isinstance(node, ast.DictComp):
                if _span(node.key) == span:
                    return node
        return None

    def _loop_with_iter(self, span):
        for node in ast.walk(self.unit_node):
            if isinstance(node, (ast.For, ast.AsyncFor, ast.comprehension)):
                if _span(node.iter) == span:
                    return node
        return None

    def jumps(self, code):
        """Map each conditional jump in ``code`` to the condition it tests."""
        instructions = list(dis.get_instructions(code))
        groups = {}  # span -> list of (index, instruction)
        for index, ins in enumerate(instructions):
            if ins.opname in JUMPS or ins.opname == "FOR_ITER":
                if ins.positions is None or ins.positions.lineno is None:
                    continue
                prev = instructions[index - 1].opname if index else ""
                if prev in ("WITH_EXCEPT_START", "TO_BOOL") and index > 1:
                    # ``with`` exit handling is not a source-level decision
                    if instructions[index - 2].opname == "WITH_EXCEPT_START":
                        continue
                if prev == "WITH_EXCEPT_START":
                    continue
                span = tuple(ins.positions)
                groups.setdefault(span, []).append((index, ins))
        result = []
        for span, items in groups.items():
            node = self.by_span.get(span)
            for position, (index, ins) in enumerate(items):
                cond, invert = self._resolve(node, span, ins, position, items, instructions, index)
                if cond is None:
                    continue
                fall = instructions[index + 1].offset if index + 1 < len(instructions) else -1
                result.append(Jump(ins.offset, fall, ins.opname, cond, invert))
        return result

    def _resolve(self, node, span, ins, position, items, instructions, index):
        if ins.opname == "FOR_ITER":
            loop = self._loop_with_iter(span)
            text = self._text(node) if node is not None else "?"
            line = span[0]
            col = span[2]
            if loop is not None:
                target = self._text(loop.target)
                text = f"for {target} in {text}"
            return (
                Condition(f"L{line}:{col}", line, text, "vòng lặp for", ("lặp", "thoát")),
                False,
            )
        prev = instructions[index - 1].opname if index else ""
        if prev == "CHECK_EXC_MATCH" or (
            prev == "TO_BOOL" and index > 1 and instructions[index - 2].opname == "CHECK_EXC_MATCH"
        ):
            if isinstance(node, ast.ExceptHandler):
                exc = self._text(node.type) if node.type is not None else "BaseException"
                return (
                    Condition(
                        f"L{node.lineno}:{node.col_offset}",
                        node.lineno,
                        f"except {exc}",
                        "except",
                        ("khớp", "không khớp"),
                    ),
                    False,
                )
            if node is None:
                return None, False
            return (
                self._condition(node, kind="except", outcomes=("khớp", "không khớp")),
                False,
            )
        if node is None:
            return None, False
        if isinstance(node, ast.BoolOp):
            # value context: one jump per operand (except the last), in order
            operands = node.values[:-1]
            if position < len(operands):
                return self._condition(_strip_not(operands[position])), False
            return None, False
        comp = self._comprehension_with_elt(span)
        if comp is not None and id(node) not in self.kind_of:
            leaves = [leaf for gen in comp.generators for c in gen.ifs for leaf in _flatten(c)]
            if position < len(leaves):
                return self._condition(leaves[position]), False
            return None, False
        invert = isinstance(node, ast.Compare) and any(
            isinstance(op, ast.IsNot) for op in node.ops
        )
        return self._condition(node), invert


def outcome(jump, taken):
    """Outcome label of ``jump.condition`` when the jump is taken or not."""
    cond = jump.condition
    if jump.opname == "FOR_ITER":
        return "thoát" if taken else "lặp"
    if cond.kind == "case":
        # every pattern test jumps to the next case when it does not match
        return "không khớp" if taken else "khớp"
    if cond.kind == "except":
        value = (not taken) if jump.opname == "POP_JUMP_IF_FALSE" else taken
        return "khớp" if value else "không khớp"
    if jump.opname == "POP_JUMP_IF_FALSE":
        value = not taken
    elif jump.opname == "POP_JUMP_IF_TRUE":
        value = taken
    else:  # ``x is None`` / ``x is not None`` compiled to a None test
        is_none = taken if jump.opname == "POP_JUMP_IF_NONE" else not taken
        value = (not is_none) if jump.invert_none else is_none
    return "Đúng" if value else "Sai"


@lru_cache(maxsize=None)
def module_code(path):
    source = path.read_text(encoding="utf-8")
    return compile(source, str(path), "exec")


def code_objects_in(code, lo, hi):
    """All code objects (recursively) whose first line is within [lo, hi]."""
    found = []
    stack = [code]
    while stack:
        current = stack.pop()
        for const in current.co_consts:
            if hasattr(const, "co_code"):
                stack.append(const)
                if lo <= const.co_firstlineno <= hi:
                    found.append(const)
    return found
