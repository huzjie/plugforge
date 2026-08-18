# -*- coding: utf-8 -*-
from plugforge.utils.semver import SemVer, VersionRange


def test_parse():
    assert str(SemVer.parse("1.2.3")) == "1.2.3"
    assert str(SemVer.parse("v1.2.3-beta.1")) == "1.2.3-beta.1"
    assert str(SemVer.parse("1")) == "1.0.0"
    assert str(SemVer.parse("1.2")) == "1.2.0"


def test_ordering():
    assert SemVer.parse("1.2.3") > SemVer.parse("1.2.2")
    assert SemVer.parse("1.0.0") > SemVer.parse("1.0.0-beta")


def test_range():
    assert VersionRange("^1.2.0").match("1.9.0")
    assert not VersionRange("^1.2.0").match("2.0.0")
    assert VersionRange(">=1.0,<2.0").match("1.5.0")
    assert not VersionRange(">=1.0,<2.0").match("2.1.0")
    assert VersionRange("*").match("9.9.9")
