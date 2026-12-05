# Chạy lại các test case hộp trắng của U359 (AddSpeakerForm._render_invite) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U359.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_forms_submission_units.py::test_add_speaker_form_render_invite_passes_optional_submission[False]' `
    'Unit/whitebox/test_orga_forms_submission_units.py::test_add_speaker_form_render_invite_passes_optional_submission[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U359 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
