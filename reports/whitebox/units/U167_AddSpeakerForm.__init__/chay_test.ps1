# Chạy lại các test case hộp trắng của U167 (AddSpeakerForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U167.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_forms_submission_units.py::test_add_speaker_form_init_bound_skips_invite_initial' `
    'Unit/whitebox/test_orga_forms_submission_units.py::test_add_speaker_form_init_standalone_multi_locale_renders_missing_variant'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U167 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
