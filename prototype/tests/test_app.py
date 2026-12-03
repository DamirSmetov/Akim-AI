# SPDX-License-Identifier: Apache-2.0
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).parent.parent / "app.py")


def test_app_renders_without_errors():
    at = AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    assert len(at.metric) == 4


def test_classifier_widget_returns_a_category():
    at = AppTest.from_file(APP, default_timeout=60).run()
    at.text_input[0].set_value("Огромная яма на дороге").run()
    assert not at.exception
    assert any("Category:" in s.value for s in at.success)
