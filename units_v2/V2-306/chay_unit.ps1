# Chạy kiểm thử tái lập cho V2-306 (WriteSessionMailForm.speaker_only_recipients)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_phan_hoach/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py -v --no-cov
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_bien/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_306'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py -v --cov=pretalx --cov-branch --cov-fail-under=0 --cov-report=term
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_306 --unit V2-306
} finally {
    Pop-Location
}
