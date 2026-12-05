# Chạy lại các test case hộp trắng của U366 (SpeakerTable.render_speaker_type) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U366.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py::test_speaker_table_render_speaker_type[False-Self-managed]' `
    'Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py::test_speaker_table_render_speaker_type[True-Managed]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U366 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
