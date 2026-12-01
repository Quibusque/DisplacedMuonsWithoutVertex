import numpy as np


def make_edges(bins=None, range=None, nbins=None):
    if bins is not None:
        return np.asarray(bins, dtype=float)
    if range is None or nbins is None:
        raise ValueError("Provide either bins, or both range and nbins")
    return np.linspace(range[0], range[1], nbins + 1)


def make_hist(values, bins=None, range=None, nbins=None, weights=None, flow=False):
    """Histogram a flat 1D array. Jagged (per-event) arrays must be flattened by the caller."""
    edges = make_edges(bins, range, nbins)
    values = np.asarray(values, dtype=float)
    weights = np.ones_like(values) if weights is None else np.asarray(weights, dtype=float)

    if flow:
        values = np.clip(values, edges[0], edges[-1])

    counts, _ = np.histogram(values, bins=edges, weights=weights)
    sumw2, _ = np.histogram(values, bins=edges, weights=weights**2)
    return counts, edges, np.sqrt(sumw2)


def normalize(counts, errors):
    total = counts.sum()
    if total == 0:
        return counts, errors
    return counts / total, errors / total
