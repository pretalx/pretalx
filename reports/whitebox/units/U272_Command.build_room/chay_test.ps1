# Chạy lại các test case hộp trắng của U272 (Command.build_room) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U272.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U272_Command_build_room.py::test_build_room_splits_camel_case_color_and_creates_room'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U272 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
