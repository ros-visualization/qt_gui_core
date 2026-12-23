^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package qt_dotgraph
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

2.11.3 (2026-12-23)
-------------------

2.11.2 (2026-12-10)
-------------------

2.11.1 (2026-06-18)
-------------------
* Removed dead code, Python 2 to 3 modernization and other fixes (`#333 <https://github.com/ros-visualization/qt_gui_core/issues/333>`_) (`#338 <https://github.com/ros-visualization/qt_gui_core/issues/338>`_)
* Contributors: mergify[bot]

2.11.0 (2026-05-06)
-------------------
* More qt6 fixes (`#334 <https://github.com/ros-visualization/qt_gui_core/issues/334>`_) (`#335 <https://github.com/ros-visualization/qt_gui_core/issues/335>`_)
  (cherry picked from commit 62f29544c4061006f9c09c3dfa4bf2895e8126e0)
  Co-authored-by: Alejandro Hernández Cordero <ahcorde@gmail.com>
* Contributors: mergify[bot]

2.10.7 (2026-04-27)
-------------------

2.10.6 (2026-04-27)
-------------------

2.10.5 (2026-04-24)
-------------------

2.10.4 (2026-04-13)
-------------------
* Support qt6 (`#293 <https://github.com/ros-visualization/qt_gui_core/issues/293>`_)
* Contributors: Alejandro Hernández Cordero

2.10.3 (2026-03-30)
-------------------
* Ignore case when asserting snippet presence in tests (`#314 <https://github.com/ros-visualization/qt_gui_core/issues/314>`_)
* Contributors: Scott K Logan

2.10.2 (2025-10-09)
-------------------
* Fix setupTools deprecations (`#308 <https://github.com/ros-visualization/qt_gui_core/issues/308>`_)
* Contributors: mosfet80

2.10.1 (2025-05-19)
-------------------

2.10.0 (2025-04-28)
-------------------

2.9.1 (2025-04-28)
------------------

2.9.0 (2024-12-20)
------------------
* Convert qt_dotgraph to a pure Python package. (`#300 <https://github.com/ros-visualization/qt_gui_core/issues/300>`_)
* Contributors: Chris Lalancette

2.8.3 (2024-11-20)
------------------
* Cleanup qt_dotgraph and make the tests more robust. (`#296 <https://github.com/ros-visualization/qt_gui_core/issues/296>`_)
* Contributors: Chris Lalancette

2.8.2 (2024-07-10)
------------------

2.8.1 (2024-06-25)
------------------
* Skip running the tests on Windows Debug. (`#292 <https://github.com/ros-visualization/qt_gui_core/issues/292>`_)
* Contributors: Chris Lalancette

2.8.0 (2024-04-26)
------------------

2.7.4 (2024-04-16)
------------------
* Handle empty dotcode nodes. (`#290 <https://github.com/ros-visualization/qt_gui_core/issues/290>`_)
* Contributors: Chris Lalancette

2.7.3 (2024-03-28)
------------------
* Small fix for modern flake8. (`#289 <https://github.com/ros-visualization/qt_gui_core/issues/289>`_)
* Contributors: Chris Lalancette

2.7.2 (2024-02-07)
------------------

2.7.1 (2023-12-26)
------------------

2.7.0 (2023-08-21)
------------------

2.6.0 (2023-06-07)
------------------

2.5.0 (2023-04-28)
------------------

2.4.1 (2023-04-11)
------------------

2.4.0 (2023-02-14)
------------------

2.3.2 (2022-11-02)
------------------
* Add in LICENSE file
* Contributors: Chris Lalancette

2.3.1 (2022-08-15)
------------------
* Cast drawLine input arguments to int (`#264 <https://github.com/ros-visualization/qt_gui_core/issues/264>`_) (`#265 <https://github.com/ros-visualization/qt_gui_core/issues/265>`_)
* Contributors: mergify[bot]

2.3.0 (2022-05-10)
------------------

2.2.0 (2022-03-01)
------------------

2.1.1 (2022-01-14)
------------------

2.1.0 (2021-11-02)
------------------

2.0.1 (2021-04-29)
------------------

2.0.0 (2021-01-26)
------------------

1.1.2 (2020-09-18)
------------------
* add API to set edge tooltip (`#237 <https://github.com/ros-visualization/qt_gui_core/issues/237>`_)

1.1.1 (2020-08-03)
------------------

1.1.0 (2020-05-27)
------------------

1.0.9 (2020-05-26)
------------------

1.0.8 (2020-05-05)
------------------
* please flake8 (`#207 <https://github.com/ros-visualization/qt_gui_core/issues/207>`_)
* use the portable way to decide the line break (`#200 <https://github.com/ros-visualization/qt_gui_core/issues/200>`_)
* make tests more flexible in terms of whitespaces (`#191 <https://github.com/ros-visualization/qt_gui_core/issues/191>`_, `#193 <https://github.com/ros-visualization/qt_gui_core/issues/193>`_)

1.0.7 (2019-09-30)
------------------

1.0.6 (2019-06-10)
------------------

1.0.4 (2019-02-08)
------------------
* skip pydot/pygraphviz tests when unavailable (`#161 <https://github.com/ros-visualization/qt_gui_core/issues/161>`_)
* remove obsolete maintainer (`#159 <https://github.com/ros-visualization/qt_gui_core/issues/159>`_)

1.0.3 (2018-12-11)
------------------

1.0.2 (2018-12-11)
------------------

1.0.1 (2018-12-11)
------------------
* fix build type (`#155 <https://github.com/ros-visualization/qt_gui_core/issues/155>`_)

1.0.0 (2018-12-10)
------------------
* use ament_lint_auto (`#136 <https://github.com/ros-visualization/qt_gui_core/issues/136>`_)
* update tests (`#133 <https://github.com/ros-visualization/qt_gui_core/issues/133>`_)
* port to ROS 2 (`#135 <https://github.com/ros-visualization/qt_gui_core/issues/135>`_)
* autopep8 (`#123 <https://github.com/ros-visualization/qt_gui_core/issues/123>`_)

0.3.11 (2018-08-29)
-------------------

0.3.10 (2018-08-05)
-------------------

0.3.9 (2018-08-03)
------------------

0.3.8 (2017-11-03)
------------------
* add recursive subgraph parsing, box3d shape, graphics items now immediately parented (`#87 <https://github.com/ros-visualization/qt_gui_core/issues/87>`_)

0.3.7 (2017-10-25)
------------------
* Fix for Python 3 compatibility (`#106 <https://github.com/ros-visualization/qt_gui_core/issues/106>`_)

0.3.6 (2017-08-03)
------------------

0.3.5 (2017-07-27)
------------------
* avoid collision of topic nodes with / and \_ (`#95 <https://github.com/ros-visualization/qt_gui_core/pull/95>`_)
* small fixes for Python3 compatibility (`#88 <https://github.com/ros-visualization/qt_gui_core/pull/88>`_)
* remove color item added unintentionally (`#86 <https://github.com/ros-visualization/qt_gui_core/pull/86>`_)
* fix missing label coloring on hover (`#85 <https://github.com/ros-visualization/qt_gui_core/pull/85>`_)
* parse subgraphs recursively (`#72 <https://github.com/ros-visualization/qt_gui_core/issues/72>`_)

0.3.4 (2017-01-24)
------------------
* use Python 3 compatible syntax (`#81 <https://github.com/ros-visualization/qt_gui_core/pull/81>`_)
* fix label size in dot graphs (`#75 <https://github.com/ros-visualization/qt_gui_core/pull/75>`_)

0.3.3 (2016-09-19)
------------------
* work with newer pydot versions (`#70 <https://github.com/ros-visualization/qt_gui_core/pull/70>`_)
* make penwidth attribute optional

0.3.2 (2016-04-21)
------------------

0.3.1 (2016-04-18)
------------------
* fix imports with Qt 5

0.3.0 (2016-04-01)
------------------
* switch to Qt5 (`#64 <https://github.com/ros-visualization/qt_gui_core/pull/64>`_)

0.2.30 (2016-03-30)
-------------------
* use same color for arrows as for the edge (`#60 <https://github.com/ros-visualization/qt_gui_core/issues/60>`_)
* add ability to specify tooltips for nodes (`#61 <https://github.com/ros-visualization/qt_gui_core/pull/61>`_)

0.2.29 (2015-09-19)
-------------------

0.2.28 (2015-06-08)
-------------------
* skip subgraphs without a bounding box (`ros-visualization/rqt_common_plugins#321 <https://github.com/ros-visualization/rqt_common_plugins/issues/321>`_)

0.2.27 (2015-04-29)
-------------------
* add optional style argument for edges (`#51 <https://github.com/ros-visualization/qt_gui_core/pull/51>`_)
* fix tests (`#53 <https://github.com/ros-visualization/qt_gui_core/pull/53>`_)

0.2.26 (2014-08-18)
-------------------

0.2.25 (2014-07-10)
-------------------

0.2.24 (2014-05-21)
-------------------
* add work around for pydot bug in Saucy (`#42 <https://github.com/ros-visualization/qt_gui_core/issues/42>`_)
* fix regression 0.2.23 (`#41 <https://github.com/ros-visualization/qt_gui_core/issues/41>`_)

0.2.23 (2014-05-07)
-------------------
* add support for edge coloring and changing of pen width

0.2.22 (2014-03-04)
-------------------

0.2.21 (2014-02-12)
-------------------

0.2.20 (2014-01-19)
-------------------

0.2.19 (2014-01-08)
-------------------

0.2.18 (2013-10-09)
-------------------
* improve startup time (`#28 <https://github.com/ros-visualization/qt_gui_core/issues/28>`_)
* added kwarg for subgraphlabel
* change maintainer of qt_dotgraph (`#27 <https://github.com/ros-visualization/qt_gui_core/issues/27>`_)

0.2.17 (2013-08-21)
-------------------
* fix the name/label issue with pygraphviz

0.2.16 (2013-06-06)
-------------------

0.2.15 (2013-04-02)
-------------------

0.2.14 (2013-03-28 22:42)
-------------------------

0.2.13 (2013-03-28 18:08)
-------------------------

0.2.12 (2013-01-17)
-------------------

0.2.11 (2013-01-13)
-------------------

0.2.10 (2013-01-11)
-------------------
* skip subgraphs with empty bounding box
* use color for pydot subgraphs
* fix (not used) pygraphviz backend

0.2.9 (2012-12-21)
------------------
* first public release for Groovy
