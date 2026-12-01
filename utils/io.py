import json

import pandas as pd
import uproot

with open("config.json", encoding="utf-8") as config_file:
    config = json.load(config_file)

FILE_INPUT_DIR = config["FILE_INPUT_DIR"]
FILE_TEMPLATE = config["FILE_TEMPLATE"]
TREE_NAME = config["TREE_NAME"]

EVENT_ID_BRANCHES = ["evt_run", "evt_lumi", "evt_event"]


def sample_path(category, mass, ctau):
    return f"{FILE_INPUT_DIR}/{category}/" + FILE_TEMPLATE.format(mass=mass, ctau=ctau)


def open_tree(category, mass, ctau):
    return uproot.open(f"{sample_path(category, mass, ctau)}:{TREE_NAME}")


def load_events(category, mass, ctau, branches):
    tree = open_tree(category, mass, ctau)
    df = tree.arrays(EVENT_ID_BRANCHES + branches, library="pd")
    return df.assign(category=category, mass=mass, ctau=ctau)


def load_muons(category, mass, ctau, branches):
    """Event-level ak.Array: event IDs are scalars, muon branches are jagged (one list per event)."""
    return open_tree(category, mass, ctau).arrays(EVENT_ID_BRANCHES + branches)
