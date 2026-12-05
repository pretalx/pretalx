# Chạy lại các test case hộp trắng của U088 (Command.build_cfp_stage) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U088.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U088_Command_build_cfp_stage.py::test_build_cfp_stage_creates_submissions_and_adds_extra_speakers'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U088 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
