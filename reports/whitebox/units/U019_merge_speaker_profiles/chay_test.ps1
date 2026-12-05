# Chạy lại các test case hộp trắng của U019 (merge_speaker_profiles) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U019.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_merges_fields_picture_availability_answers_roles_and_mails' `
    'Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_handles_survivor_defaults_and_empty_relations' `
    'Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_without_notes_or_merged_picture'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U019 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
