# U268 (PretalxAdminEmailHandler.emit) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.utils.log import AdminEmailHandler
from pretalx.common.exceptions import PretalxAdminEmailHandler, PretalxCeleryExceptionReporter


@pytest.mark.parametrize('record, should_call_super', [(SimpleNamespace(), True), (SimpleNamespace(request=SimpleNamespace(path='/orga/event/')), True)], ids=['U268-BB-01', 'U268-BB-02'])
def test_pretalx_admin_email_handler_emit(mocker, record, should_call_super):
    mock_super_emit = mocker.patch.object(AdminEmailHandler, "emit", return_value="sent")
    handler = PretalxAdminEmailHandler()
    result = handler.emit(record)
    if should_call_super:
        mock_super_emit.assert_called_once_with(record)
    else:
        assert result is None
        mock_super_emit.assert_not_called()
