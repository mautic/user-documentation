# Configuration file for the Sphinx documentation builder.

import sys, os
import sphinx_rtd_theme

sys.path.append(os.path.abspath('ext'))
sys.path.append('.')

from links.link import *
from links import *

# -- Project information

project = 'Mautic Documentation'
copyright = '2021, Mautic'
author = 'Mautic'

release = '0.1'
version = '0.1.0'

# -- General configuration

source_suffix = ['.rst', '.md']

extensions = [
    'xref',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx_rtd_theme',
    'sphinx.ext.viewcode',
    'sphinx.ext.autosectionlabel',
    'myst_parser'
]

myst_enable_extensions = [
    "linkify",
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']

html_static_path = ['css']

# GH Edit button

html_context = {
    "display_github": True,  # Integrate GitHub
    "github_user": "mautic",  # Username
    "github_repo": "user-documentation",  # Repository name
    "github_version": "5.2",  # Branch name
    "conf_py_path": "/docs/",  # Path in the repository to conf.py
}

# -- Options for HTML output

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

# -- Options for EPUB output
epub_show_urls = 'footnote'

# -- Internationalisation configuration

locale_dirs = ['locale']

# Please add links here that do not pass the "make checklinks" check.
# A little context on the reason for ignoring is greatly appreciated!

linkcheck_ignore = [
    # Anchors are picked up as broken
    r"https://docs.mautic.org/en/setup/cron-jobs#webhooks",
    r"https://contribute.mautic.org/contributing-to-mautic/tester#setting-up-a-local-testing-environment",
    # Twilio blocks the checker domain-wide.
    r"https://support.twilio.com/*",
    # This is a demo URL and should not be checked
    r"https://api-ssl.bitly.com/*",
    # This domain blocks the checker (403 Client Error).
    r"https://linuxize.com/*",
    # The GitHub Search UI requires users to be authenticated with session cookies, which we can't set up programmatically
    r"https://github.com/search*",
    # Requires authentication.
    r"https://www.maxmind.com/en/accounts/current*",
    # 403 client error from these domains
    r"https://www.maxmind.com/en/home",
    r"https://www.maxmind.com/en/geolite2/signup",
    r"https://support.maxmind.com/hc/en-us/search*",
    r"https://dev.mysql.com/doc/refman/5.7/en/regexp.html",
    # 400 client error from this domain
    r"https://developers.facebook.com/products/facebook-login/",
    # 403 client error from this domain
    r"https://www.vtiger.com/",
    # 403 client error from this domain (anti-bot block; URL works in a browser)
    r"https://www.howtoforge.com/a-short-introduction-to-cron-jobs",
    # 415 client error from this domain (WAF rejects the checker; URL works in a browser)
    r"https://aivie.ch/*",
    # HTTPS requests to this domain time out for the checker (read timeout=30)
    r"https://www.nano-editor.org/*",
]
