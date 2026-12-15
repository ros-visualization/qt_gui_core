# Copyright 2026 Open Source Robotics Foundation, Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
#    * Redistributions of source code must retain the above copyright
#      notice, this list of conditions and the following disclaimer.
#
#    * Redistributions in binary form must reproduce the above copyright
#      notice, this list of conditions and the following disclaimer in the
#      documentation and/or other materials provided with the distribution.
#
#    * Neither the name of the copyright holder nor the names of its
#      contributors may be used to endorse or promote products derived from
#      this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

import os

from qt_gui import help_provider
from qt_gui.help_provider import HelpProvider

PACKAGE_XML = """<?xml version="1.0"?>
<package format="3">
  <name>{name}</name>
  <version>1.0.0</version>
  <description>A test package.</description>
  <maintainer email="someone@example.com">Someone</maintainer>
  <license>BSD</license>
  {urls}
</package>
"""


class Descriptor:

    def __init__(self, package_name):
        self._attributes = {'package_name': package_name}

    def attributes(self):
        return self._attributes


def install_package(prefix, name, urls):
    share = os.path.join(prefix, 'share', name)
    os.makedirs(share)
    with open(os.path.join(share, 'package.xml'), 'w') as f:
        f.write(PACKAGE_XML.format(name=name, urls=urls))


def request_help(monkeypatch, prefix, name):
    opened = []
    monkeypatch.setattr(help_provider, 'get_package_path', lambda package: str(prefix))
    monkeypatch.setattr(help_provider.webbrowser, 'open', opened.append)
    HelpProvider().plugin_help_request(Descriptor(name))
    return opened


def test_opens_website_url(monkeypatch, tmp_path):
    install_package(tmp_path, 'my_plugin', (
        '<url type="repository">https://example.com/repo</url>\n'
        '  <url type="website">https://example.com/docs</url>'))
    assert request_help(monkeypatch, tmp_path, 'my_plugin') == ['https://example.com/docs']


def test_opens_first_url_without_website(monkeypatch, tmp_path):
    install_package(tmp_path, 'my_plugin', '<url type="repository">https://example.com/repo</url>')
    assert request_help(monkeypatch, tmp_path, 'my_plugin') == ['https://example.com/repo']


def test_no_url(monkeypatch, tmp_path):
    install_package(tmp_path, 'my_plugin', '')
    assert request_help(monkeypatch, tmp_path, 'my_plugin') == []


def test_missing_package_xml(monkeypatch, tmp_path):
    assert request_help(monkeypatch, tmp_path, 'my_plugin') == []
