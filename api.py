from fastapi import FastAPI

from loader import load_network
from nrp import compute_nrp

app = FastAPI()


@app.get("/nrp")
def get_nrp(source: str):
    network = load_network("data/deneme_agac.csv")
    if source not in network:
        return {"error": "Node not found"}
    return compute_nrp(network, source)