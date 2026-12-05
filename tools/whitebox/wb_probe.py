"""pytest plugin: record which condition outcomes each test exercises.

Usage (from ``kiemthu_tests``)::

    PYTHONPATH=../tools/whitebox python -m pytest Unit/whitebox \
        -p wb_probe --wb-probe=../reports/whitebox/data/probe_wb.json

It listens to ``sys.monitoring`` BRANCH events (Python 3.12+), keeps only the
code objects of the 400 sampled units, and maps every conditional jump to the
source condition with :mod:`wb_conditions`.  The output JSON holds, for each
test, the ``(unit, condition, outcome)`` triples it reached, plus the test's
``parametrize`` values.  It runs alongside coverage.py (which uses
``sys.settrace``) without interfering with it.
"""

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import pytest

from wb_conditions import UnitConditions, outcome
from wb_units import load_units, parse_file

MON = sys.monitoring
TOOL_ID = 3  # ids 0/1/2/5 are reserved for debugger/coverage/profiler/optimizer


def pytest_addoption(parser):
    parser.addoption("--wb-probe", default=None, help="write condition hits to this JSON file")


class Probe:
    def __init__(self, output):
        self.output = Path(output)
        self.units_by_file = defaultdict(list)
        for unit in load_units():
            source, _ = parse_file(unit.path)
            self.units_by_file[_norm(str(unit.path))].append(
                (unit.start, unit.end, unit.uid, UnitConditions(source, unit.node))
            )
        self.code_info = {}
        self.current = None
        self.hits = defaultdict(set)
        self.tests = {}

    # -- sys.monitoring -------------------------------------------------
    def start(self):
        MON.use_tool_id(TOOL_ID, "wb_probe")
        MON.register_callback(TOOL_ID, MON.events.BRANCH, self.on_branch)
        MON.set_events(TOOL_ID, MON.events.BRANCH)

    def stop(self):
        MON.set_events(TOOL_ID, 0)
        MON.register_callback(TOOL_ID, MON.events.BRANCH, None)
        MON.free_tool_id(TOOL_ID)

    def classify(self, code):
        candidates = self.units_by_file.get(_norm(code.co_filename))
        if not candidates:
            return None
        for lo, hi, uid, conditions in candidates:
            if lo <= code.co_firstlineno <= hi:
                return uid, {jump.offset: jump for jump in conditions.jumps(code)}
        return None

    def on_branch(self, code, offset, destination):
        info = self.code_info.get(code, False)
        if info is False:
            info = self.code_info[code] = self.classify(code)
        if info is None:
            return MON.DISABLE
        uid, jumps = info
        jump = jumps.get(offset)
        if jump is None:
            return MON.DISABLE
        if self.current is not None:
            taken = destination != jump.fallthrough
            self.hits[self.current].add((uid, jump.condition.key, outcome(jump, taken)))
        return None

    # -- pytest hooks ---------------------------------------------------
    @pytest.hookimpl(tryfirst=True)
    def pytest_runtest_setup(self, item):
        params = {}
        callspec = getattr(item, "callspec", None)
        if callspec is not None:
            params = {key: _short(value) for key, value in callspec.params.items()}
        self.tests[item.nodeid] = {
            "file": str(Path(item.fspath).name),
            "function": getattr(item, "originalname", item.name),
            "params": params,
        }

    def pytest_runtest_logstart(self, nodeid, location):
        self.current = nodeid

    def pytest_runtest_logfinish(self, nodeid, location):
        self.current = None

    def pytest_sessionfinish(self, session):
        self.stop()
        data = {
            "tests": self.tests,
            "hits": {
                nodeid: sorted(list(hit) for hit in hits)
                for nodeid, hits in self.hits.items()
            },
        }
        self.output.parent.mkdir(parents=True, exist_ok=True)
        self.output.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def _short(value, limit=80):
    text = repr(value)
    return text if len(text) <= limit else text[: limit - 1] + "…"


def pytest_configure(config):
    output = config.getoption("--wb-probe")
    if output:
        probe = Probe(output)
        config.pluginmanager.register(probe, "wb_probe_instance")
        probe.start()


def _norm(path):
    return os.path.normcase(os.path.abspath(path))
