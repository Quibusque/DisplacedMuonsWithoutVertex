import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import mplhep as hep

from utils.histograms import make_hist, normalize

hep.style.use("CMS")


def plot_overlay(datasets, xlabel, outpath, bins=None, range=None, nbins=None,
                 flow=True, density=True, logy=False, title=None):
    """datasets: {label: flat 1D array of values to histogram}."""
    fig, ax = plt.subplots()

    for label, values in datasets.items():
        counts, edges, errors = make_hist(values, bins=bins, range=range, nbins=nbins, flow=flow)
        if density:
            counts, errors = normalize(counts, errors)
        hep.histplot(counts, edges, yerr=errors, ax=ax, label=label)

    ax.set_xlabel(xlabel)
    ax.set_ylabel("Fraction of entries" if density else "Entries")
    if logy:
        ax.set_yscale("log")
    ax.legend(title=title)
    hep.cms.label("Preliminary", data=False, com=13.6, ax=ax)

    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    fig.savefig(f"{outpath}.png")
    plt.close(fig)
