from types import SimpleNamespace as NS
from unittest import mock

import pytest

from pretalx.common.tasks import task_cleanup_file, task_generate_thumbnails, task_process_image
from pretalx.event.models import Event

IMG = "pretalx.common.image."


@pytest.fixture
def image():
    return NS(name="event/a.png", path="/media/event/a.png")


@pytest.fixture
def get_image(mocker, image):
    return mocker.patch(IMG + "get_image_for_model", return_value=image)


def _process(**kw):
    return task_process_image(**{"model": "Event", "pk": 1, "field": "logo", "generate_thumbnail": False, **kw})


def test_U210_BB_01(mocker, get_image, image):
    proc = mocker.patch(IMG + "process_image")
    scopes = mocker.patch("pretalx.common.tasks.scopes_disabled")
    _process(generate_thumbnail=True)
    proc.assert_called_once_with(image=image, generate_thumbnail=True)
    scopes.assert_called_once()


def test_U210_BB_02(mocker, get_image):
    proc = mocker.patch(IMG + "process_image")
    _process(name="event/a.png")
    proc.assert_called_once()


def test_U210_BB_03(mocker):
    proc = mocker.patch(IMG + "process_image")
    assert task_process_image(model="Room", pk=1, field="image", generate_thumbnail=False) is None
    proc.assert_not_called()


def test_U210_BB_04(mocker, get_image, image):
    image.name = "event/b.png"
    proc = mocker.patch(IMG + "process_image")
    assert _process(name="event/a.png") is None
    proc.assert_not_called()


def test_U210_BB_05(mocker, get_image):
    mocker.patch(IMG + "process_image", side_effect=OSError)
    logger = mocker.patch("pretalx.common.tasks.logger")
    _process()
    logger.exception.assert_called_once_with("Could not process image %s", "/media/event/a.png")


def test_U210_BB_06(mocker, get_image):
    mocker.patch(IMG + "process_image", side_effect=RuntimeError)
    with pytest.raises(RuntimeError):
        _process()


def _thumbs(pk=1):
    return task_generate_thumbnails(model="Event", pk=pk, field="logo")


def test_U235_BB_01(mocker, get_image, image):
    create = mocker.patch(IMG + "create_thumbnail")
    _thumbs()
    assert create.call_args_list == [mock.call(image, "tiny"), mock.call(image, "default")]


@pytest.mark.django_db
def test_U235_BB_02(mocker):
    create = mocker.patch(IMG + "create_thumbnail")
    assert _thumbs(pk=999) is None
    create.assert_not_called()


def test_U235_BB_03(mocker, get_image, image):
    create = mocker.patch(IMG + "create_thumbnail", side_effect=[ValueError, None])
    logger = mocker.patch("pretalx.common.tasks.logger")
    _thumbs()
    logger.exception.assert_called_once_with("Could not regenerate %s thumbnail for %s", "tiny", image.path)
    assert create.call_args_list[1] == mock.call(image, "default")


def test_U235_BB_04(mocker, get_image):
    mocker.patch(IMG + "create_thumbnail", side_effect=KeyError)
    with pytest.raises(KeyError):
        _thumbs()


@pytest.fixture
def storage(mocker):
    return mocker.patch("pretalx.common.tasks.default_storage")


@pytest.fixture
def afile(tmp_path):
    path = tmp_path / "a.png"
    path.write_bytes(b"x")
    return str(path)


def _with_instance(mocker, logo_path):
    qs = mocker.Mock()
    qs.first.return_value = NS(logo=NS(path=logo_path))
    mocker.patch.object(Event.objects, "filter", return_value=qs)


def test_U157_BB_01(mocker, storage, afile):
    _with_instance(mocker, afile)
    task_cleanup_file(model="Event", pk=1, field="logo", path=afile)
    storage.delete.assert_not_called()


def test_U157_BB_02(mocker, storage, afile, tmp_path):
    _with_instance(mocker, str(tmp_path / "b.png"))
    task_cleanup_file(model="Event", pk=1, field="logo", path=afile)
    storage.delete.assert_called_once_with(afile)


@pytest.mark.django_db
def test_U157_BB_03(storage, afile):
    task_cleanup_file(model="Event", pk=999, field="logo", path=afile)
    storage.delete.assert_called_once_with(afile)


@pytest.mark.parametrize(
    "model, field", [("Room", "image"), ("CachedFile", "file")], ids=["U157-BB-04", "U157-BB-05"]
)
def test_cleanup_unknown_model(storage, afile, model, field):
    assert task_cleanup_file(model=model, pk=1, field=field, path=afile) is None
    storage.delete.assert_not_called()


@pytest.mark.django_db
def test_U157_BB_06(storage, tmp_path):
    task_cleanup_file(model="Event", pk=999, field="logo", path=str(tmp_path / "none.png"))
    storage.delete.assert_not_called()


@pytest.mark.django_db
def test_U157_BB_07(mocker, storage, afile):
    storage.delete.side_effect = OSError
    logger = mocker.patch("pretalx.common.tasks.logger")
    task_cleanup_file(model="Event", pk=999, field="logo", path=afile)
    logger.exception.assert_called_once_with("Deleting file %s failed.", afile)
