# Chạy lại các test case hộp trắng của U358 (RemoveSpeakerForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U358.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U358_RemoveSpeakerForm___init.py::test_remove_speaker_form_init_keeps_or_pops_delete_profile'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U358 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
