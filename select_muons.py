import awkward as ak

from utils.io import load_muons

if __name__ == "__main__":
    muons = load_muons("HYB", 500, 200, ["dim_pt", "dim_eta"])
    muons = muons[:5]  # 5 events only to keep the output short

    # Muon-level mask: keep muons with pt > 50 GeV and |eta| < 1.2
    muon_mask = (muons.dim_pt > 50) & (abs(muons.dim_eta) < 1.2)
    good_pt = muons.dim_pt[muon_mask]

    print("pt before:     ", muons.dim_pt)
    print("muon_mask:     ", muon_mask.tolist())
    print("pt after:      ", good_pt)

    # Event-level mask: keep events with at least 2 'good' muons
    event_mask = ak.num(good_pt) >= 2
    selected_pt = good_pt[event_mask]

    print("pt before:     ", good_pt)
    print("num good muons:", ak.num(good_pt))
    print("event_mask:    ", event_mask.tolist())
    print("pt after:      ", selected_pt)
