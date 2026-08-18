# -*- coding: utf-8 -*-
from plugforge.utils.hashing import HashChain


def test_chain_verify():
    c = HashChain()
    c.append({"a": 1})
    c.append({"b": 2})
    assert c.verify()


def test_tamper_detected():
    c = HashChain()
    c.append({"a": 1})
    data = c.to_dict()
    data["links"][0]["event"]["a"] = 999
    assert not HashChain.from_dict(data).verify()
