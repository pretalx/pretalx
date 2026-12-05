# Chạy lại các test case hộp trắng của U133 (_remap_filter) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U133.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[question_4-values4-expected4]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[question_999-values3-expected3]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[state-values5-expected5]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[submission_type-values1-expected1]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[tags-values2-expected2]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[track-values0-expected0]' `
    'Unit/whitebox/test_common_receivers_units.py::test_remap_filter_question_without_options_returns_raw_values'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U133 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
