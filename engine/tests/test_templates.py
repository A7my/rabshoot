import re

import pytest

from rabshoot_engine.render import template_samples
from rabshoot_engine.themes import TEMPLATE_IDS


def samples(**kw):
    return {s["id"]: s["html"] for s in template_samples("My Report", **kw)}


def test_every_template_renders_the_same_content():
    html = samples()
    assert tuple(html) == TEMPLATE_IDS
    for page in html.values():
        assert "My Report" in page and "online payment" in page and "#team" in page


@pytest.mark.parametrize("template_id", ["classic", "modern", "blank", "bold", "amber", "navy"])
def test_summary_numbers_shown(template_id):
    assert "Projects updated" in samples()[template_id]


def test_violet_shows_numbers_as_one_line():
    page = samples()["purple"]
    assert "1 project updated" in page and "Projects updated" not in page


def test_violet_has_no_logo():
    assert "<img" not in samples()["purple"]


def test_focus_hides_summary_numbers():
    page = samples()["focus"]
    for label in ("Projects updated", "Merged</div>", "Team highlights"):
        assert label not in page


def test_blank_has_only_greys_and_no_logo():
    page = samples()["blank"]
    colors = re.findall(r"#([0-9A-Fa-f]{6})\b", page)
    assert colors and all(c[0:2] == c[2:4] == c[4:6] for c in colors)
    assert "<img" not in page and "gradient" not in page
