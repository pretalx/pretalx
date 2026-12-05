# Chạy lại các test case hộp trắng của U103 (get_font_definitions) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U103.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U103_get_font_definitions.py::test_get_font_definitions_handles_variants_formats_and_skips'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U103 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
