import awkward as ak

from config import OUT_DIR
from utils.io import load_muons
from utils.plotting import plot_overlay

MASS = 500
BRANCHES = ["dim_pt"]


if __name__ == "__main__":

    muons_hyb = {
        "200mm": load_muons("HYB", MASS, 200, BRANCHES),
        "1000mm": load_muons("HYB", MASS, 1000, BRANCHES),
    }
    muons_tms = {
        "200mm": load_muons("TMS", MASS, 200, BRANCHES),
        "1000mm": load_muons("TMS", MASS, 1000, BRANCHES),
    }

    pt_hyb = {
        r"$c\tau$ = 200 mm": ak.flatten(muons_hyb["200mm"].dim_pt),
        r"$c\tau$ = 1000 mm": ak.flatten(muons_hyb["1000mm"].dim_pt),
    }
    pt_tms = {
        r"$c\tau$ = 200 mm": ak.flatten(muons_tms["200mm"].dim_pt),
        r"$c\tau$ = 1000 mm": ak.flatten(muons_tms["1000mm"].dim_pt),
    }

    plot_overlay(
        pt_hyb,
        xlabel=r"$p_T^{\mu}$ [GeV]",
        outpath=f"{OUT_DIR}/HYB/M{MASS}_dim_pt",
        range=(0, 1000),
        nbins=50,
        logy=False,
        title=f"HYB, $m$ = {MASS} GeV",
    )

    plot_overlay(
        pt_tms,
        xlabel=r"$p_T^{\mu}$ [GeV]",
        outpath=f"{OUT_DIR}/TMS/M{MASS}_dim_pt",
        range=(0, 1000),
        nbins=50,
        logy=False,
        title=f"dTMS-dTMS, $m$ = {MASS} GeV",
    )
