# Chạy lại các test case hộp trắng của U037 (SpeakerMergeForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U037.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py::test_speaker_merge_form_init_populates_diff_items' `
    'Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py::test_speaker_merge_form_init_omits_picture_and_availability_when_empty'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U037 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
