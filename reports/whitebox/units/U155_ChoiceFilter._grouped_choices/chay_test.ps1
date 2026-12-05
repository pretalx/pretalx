# Chạy lại các test case hộp trắng của U155 (ChoiceFilter._grouped_choices) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U155.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tables_filters_units.py::test_choice_filter_grouped_choices_handles_grouped_and_ungrouped_entries'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U155 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
