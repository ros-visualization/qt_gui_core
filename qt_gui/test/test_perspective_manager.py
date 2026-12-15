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

import pytest
from python_qt_binding.QtCore import QByteArray, QPoint, QSize, Qt
from qt_gui.perspective_manager import PerspectiveManager


@pytest.fixture
def perspective_manager():
    # the conversion methods don't rely on any state of the instance
    return PerspectiveManager.__new__(PerspectiveManager)


def _round_trip(perspective_manager, value):
    data = perspective_manager._export_value(value)
    reimported = perspective_manager._import_value(data)
    assert reimported == value
    assert type(reimported) is type(value)
    return data


@pytest.mark.parametrize('value', [
    None,
    True,
    8,
    1.5,
    'text',
    [1, 'a'],
    QSize(1, 2),
    QPoint(3, 4),
])
def test_round_trip_values(perspective_manager, value):
    data = _round_trip(perspective_manager, value)
    assert data['type'] == 'repr'


def test_round_trip_byte_array(perspective_manager):
    data = _round_trip(perspective_manager, QByteArray(b'abc'))
    assert data['type'] == 'repr(QByteArray.hex)'
    assert data['repr(QByteArray.hex)'] == "QtCore.QByteArray(b'616263')"


@pytest.mark.parametrize('value, expected_repr', [
    (Qt.ToolBarArea.BottomToolBarArea, 'QtCore.Qt.ToolBarArea(8)'),
    (Qt.ToolBarArea.NoToolBarArea, 'QtCore.Qt.ToolBarArea(0)'),
    (Qt.ToolBarArea.TopToolBarArea | Qt.ToolBarArea.BottomToolBarArea,
     'QtCore.Qt.ToolBarArea(12)'),
    (Qt.Orientation.Horizontal, 'QtCore.Qt.Orientation(1)'),
])
def test_round_trip_enums(perspective_manager, value, expected_repr):
    data = _round_trip(perspective_manager, value)
    # the representation must not contain the name of the Qt binding
    assert data == {'type': 'repr', 'repr': expected_repr}


def test_import_unknown_type(perspective_manager):
    with pytest.raises(RuntimeError):
        perspective_manager._import_value({'type': 'unknown'})
