# SPDX-FileCopyrightText: 2017-present Tobias Kunze
# SPDX-License-Identifier: Apache-2.0

import os
import sys
from pathlib import Path

from pretalx import __version__

sys.path.insert(0, str(Path("../src").resolve()))
sys.path.insert(0, str(Path("./_extensions").resolve()))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pretalx.settings")
import django
from django.conf import settings

settings.LOGGING["loggers"][""]["level"] = "INFO"
django.setup()

project = "pretalx"
copyright = "2017-present, Tobias Kunze. "  # noqa: A001 -- Sphinx convention
copyright += 'Licensed under <a href="https://creativecommons.org/licenses/by-sa/4.0/" target=_blank>CC BY-SA 4.0</a>'  # noqa: A001 -- Sphinx convention
author = "Tobias Kunze"
version = ".".join(__version__.split(".")[:2])
release = __version__

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.doctest",
    "sphinx.ext.intersphinx",
    "sphinx.ext.todo",
    "sphinx.ext.viewcode",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "sphinxcontrib.httpdomain",
    "sphinxcontrib_django",
    "changelog",
    "coderef",
]

templates_path = ["_templates"]
source_suffix = {".rst": "restructuredtext"}
master_doc = "contents"

language = "en"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

pygments_style = "sphinx"
html_static_path = [
    "_themes/pretalx_theme/static",
    "_static",
    "../src/pretalx/static/fonts/",
    "../src/pretalx/static/common/img/icons/",
    "../src/pretalx/static/common/img/logo_white.svg",
]
html_additional_pages = {"index": "index.html"}
html_extra_path = ["api/schema.yml"]
html_theme = "pretalx_theme"
html_theme_path = [str(Path("_themes").resolve())]
html_context = {
    "display_github": True,  # Integrate GitHub
    "github_user": "pretalx",  # Username
    "github_repo": "pretalx",  # Repo name
    "github_version": "main",  # Version
    "conf_py_path": "/doc/",  # Path in the checkout to the docs root
}

linkcheck_ignore = [
    "https://pretalx.example.org",
    "http://localhost",
    "http://127.0.0.1",
    "/schema.yml",
    r"https://github.com/pretalx/pretalx/issues/\d+",  # The release notes are auto generated and contain a LOT of issue links
    r"https://github.com/pretalx/pretalx/issues/new",  # Requires login
    r"https://github.com/pretalx/pretalx/discussions/new",  # Requires login
    "https://translate.pretalx.com/projects/pretalx/pretalx/#repository",  # Only accessible by admins
    "https://www.patreon.com/rixx",  # spurious errors, sigh
    "https://pypi.org/project/pretalx/#history",  # CDN/bot check breaks the check for the link anchor
    "https://www.gnu.org",  # spurious errors, and as it’s only licensing information, this is fine
]
# GitHub returns sporadic 504s that fail CI, because GitHub is a good and stable platform
linkcheck_retries = 3

htmlhelp_basename = "pretalxdoc"
autodoc_member_order = "groupwise"

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "django": (
        "https://docs.djangoproject.com/en/stable/",
        "https://docs.djangoproject.com/en/stable/_objects/",
    ),
    "django-tables2": ("https://django-tables2.readthedocs.io/en/latest/", None),
    "django-formtools": ("https://django-formtools.readthedocs.io/en/latest/", None),
    "django-i18nfield": ("https://django-i18nfield.readthedocs.io/en/latest/", None),
}
intersphinx_timeout = 10

changelog_release_header = (
    '<div class="admonition note">'
    '<p class="admonition-title">Note</p>'
    "<p>Users of <strong>pretalx.com</strong> are already on the latest version of pretalx "
    "and have access to all of the listed new features and bugfixes. "
    "Administrators of self-hosted pretalx instances can find upgrade instructions "
    '<a href="{maintenance_url}">here</a>.</p>'
    "</div>"
)
changelog_release_header_links = {"maintenance_url": "administrator/maintenance"}

copybutton_prompt_text = (
    r">>> |\.\.\. |\$ |In \[\d*\]: | {2,5}\.\.\.: | {5,8}: |# |\(env\)\$ "
)
copybutton_prompt_is_regexp = True
copybutton_line_continuation_character = "\\"


def include_redoc_for_docs(app, page_name, template_name, context, doctree):
    if page_name == "api/resources":
        app.add_js_file("redoc.standalone.js")
        app.add_js_file("rest.js")


def setup(app):
    app.connect("html-page-context", include_redoc_for_docs)
