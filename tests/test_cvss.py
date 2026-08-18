# -*- coding: utf-8 -*-
from plugforge.security.cvss import CvssScorer, cvss3_base


def test_scores():
    s = CvssScorer()
    assert s.score("critical") >= s.score("high")
    assert s.score("high") >= s.score("medium")
    assert 0 <= s.score("low") <= 10


def test_base():
    assert cvss3_base("N", "L", "N", "N", "C", "H", "H", "H") == 10.0
