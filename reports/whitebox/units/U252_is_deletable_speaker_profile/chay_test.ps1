# Chạy lại các test case hộp trắng của U252 (is_deletable_speaker_profile) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U252.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_falls_back_to_submissions_exists[False-True]' `
    'Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_rejects_non_speaker_profile' `
    'Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_rejects_unmanaged_profile' `
    'Unit/bo_test_c2/test_U252_is_deletable_speaker_profile.py::test_is_deletable_speaker_profile_uses_annotated_submission_count[0-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U252 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
