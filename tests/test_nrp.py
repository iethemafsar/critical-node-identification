from loader import load_network
from nrp import compute_nrp

def test_nrp_toy_tree():
    network = load_network("data/deneme_agac.csv")
    nrp = compute_nrp(network, "S")

    assert nrp["S"] == 1.0
    assert nrp["a"] == 0.8
    assert nrp["b"] == 0.2
    assert nrp["c"] == 0.4
    assert nrp["d"] == 0.2


#python -m pytest