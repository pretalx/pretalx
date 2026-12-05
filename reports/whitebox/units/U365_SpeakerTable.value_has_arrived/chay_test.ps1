# Chạy lại các test case hộp trắng của U365 (SpeakerTable.value_has_arrived) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U365.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py::test_speaker_table_value_has_arrived[0-True-None]' `
    'Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py::test_speaker_table_value_has_arrived[1-False-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U365 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
