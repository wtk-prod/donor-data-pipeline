"""Test de fumée : le paquet s'installe et s'importe."""

import donorpipe


def test_le_paquet_s_importe():
    assert donorpipe.__name__ == "donorpipe"
