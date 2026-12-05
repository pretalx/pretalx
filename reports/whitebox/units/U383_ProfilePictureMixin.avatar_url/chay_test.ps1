# Chạy lại các test case hộp trắng của U383 (ProfilePictureMixin.avatar_url) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U383.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py::test_avatar_url_returns_none_without_profile_picture' `
    'Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py::test_avatar_url_returns_picture_url_when_present'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U383 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
