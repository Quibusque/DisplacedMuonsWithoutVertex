import json

import awkward as ak

from utils.io import load_muons
from utils.plotting import plot_overlay

with open("config.json", encoding="utf-8") as config_file:
    config = json.load(config_file)

MASS = 500
BRANCHES = ["dim_pt"]


if __name__ == "__main__":
    for category in config["CATEGORIES"]:
        muons = {
            "200mm": load_muons(category, MASS, 200, BRANCHES),
            "1000mm": load_muons(category, MASS, 1000, BRANCHES),
        }

        pt = {
            r"$c\tau$ = 200 mm": ak.flatten(muons["200mm"].dim_pt),
            r"$c\tau$ = 1000 mm": ak.flatten(muons["1000mm"].dim_pt),
        }

        plot_overlay(
            pt,
            xlabel=r"$p_T^{\mu}$ [GeV]",
            outpath=f"{config['OUT_DIR']}/{category}/M{MASS}_dim_pt",
            range=(0, 1000),
            nbins=50,
            logy=False,
            title=f"{category}, $m$ = {MASS} GeV",
        )
