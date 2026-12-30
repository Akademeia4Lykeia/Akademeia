"""Reconstruct DYJets pairs. See README.md for Coffea sources and BSD notice."""

from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import combinations
import json
import math
import os
from pathlib import Path
import sys

import awkward as ak
import coffea
from coffea.nanoevents import NanoEventsFactory, NanoAODSchema
import ipykernel
import matplotlib
from matplotlib.figure import Figure
import numpy
import uproot

DIGEST = "159b17b34b4d13ea4960d36fb9b01f2a505cc1a5a8de0fb3cfa185154543c81c"
RULES = ("Exactly two", "Two, opposite", "All opposite pairs")


def load(path: Path) -> list:
    """Verify and read the assigned local tree once.

    Parameters
    ----------
    path : Path
        Absolute path to the Coffea sample.

    Returns
    -------
    list
        Event triples and ordered muons in native units.

    Raises
    ------
    ValueError
        Wrong input identity or alignment.
    """
    source = Path(__file__).resolve()
    packages = (coffea, ak, uproot, numpy, ipykernel, matplotlib)
    print(json.dumps(dict(pid=os.getpid(), python=sys.version, executable=sys.executable,
                          prefix=sys.prefix, conda=os.getenv("CONDA_PREFIX"),
                          isolated=sys.flags.isolated, module=str(source),
                          version=sha256(source.read_bytes()).hexdigest(),
                          packages={p.__name__: [p.__version__, p.__file__] for p in packages},
                          path=str(path), tree="Events")))
    if not path.is_absolute() or not path.is_file() or path.stat().st_size != 352599:
        raise ValueError("expected the assigned absolute 352599-byte file")
    digest = sha256(path.read_bytes()).hexdigest()
    if digest != DIGEST:
        raise ValueError(f"wrong file {digest}")
    print("Verified 352599 bytes", digest)
    events = NanoEventsFactory.from_root(
        {str(path): "Events"}, schemaclass=NanoAODSchema,
        metadata={"dataset": "DYJets"}, mode="eager"
    ).events()
    muons = ak.zip({k: events.Muon[k] for k in ("pt", "eta", "phi", "mass", "charge")})
    ids = zip(events.run.tolist(), events.luminosityBlock.tolist(), events.event.tolist(),
              strict=True)
    rows = list(zip(ids, ak.to_list(muons), strict=True))
    if len(rows) != 40 or sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("check tree length and file stability")
    print("Read 40 events")
    return rows


def momentum(muon: dict) -> tuple:
    """Convert a reconstructed muon to Cartesian components.

    Parameters
    ----------
    muon : dict
        pt and mass in GeV, azimuth in radians and pseudorapidity.

    Returns
    -------
    tuple
        Energy, px, py and pz in GeV with c = 1.
    """
    pt, phi = muon["pt"], muon["phi"]
    z = pt * math.sinh(muon["eta"])
    return math.hypot(pt, z, muon["mass"]), pt * math.cos(phi), pt * math.sin(phi), z


def select(rows: list, rule: int) -> tuple:
    """Enumerate unordered members before applying a rule.

    Parameters
    ----------
    rows : list
        Event triples and muons in original order, charges ±1.
    rule : int
        Index into RULES.

    Returns
    -------
    tuple
        Event ledger and selected pairs with mass in GeV or None if invalid.

    Raises
    ------
    ValueError
        Unexpected charge or rule.
    """
    if rule not in range(3):
        raise ValueError("unknown rule")
    unique = len({key for key, _ in rows}) == len(rows)
    ledger, pairs = [], []
    for entry, (key, muons) in enumerate(rows):
        if not unique:
            key += (DIGEST, "Events", entry)
        signs = [m["charge"] for m in muons]
        if set(signs) - {-1, 1}:
            raise ValueError("check the charge convention")
        start = len(pairs)
        for i, j in combinations(range(len(muons)), 2):
            if rule < 2 and len(muons) != 2:
                continue
            if rule and signs[i] == signs[j]:
                continue
            e, x, y, z = map(sum, zip(momentum(muons[i]), momentum(muons[j])))
            square = e*e - x*x - y*y - z*z
            mass = math.sqrt(square) if square >= 0 and math.isfinite(square) else None
            pairs.append(dict(key=key + (i, j), entry=entry,
                              charges=[signs[i], signs[j]], GeV=mass))
        ledger.append(dict(entry=entry, event=key, plus=signs.count(1),
                           minus=signs.count(-1), pairs=len(pairs)-start))
    return ledger, pairs


def changes(before: list, after: list) -> dict:
    """Compare original identities including repeated occurrences.

    Parameters
    ----------
    before, after : list
        Pair records from the same input.

    Returns
    -------
    dict
        Keys lost and gained, repeated once per difference.
    """
    a, b = (Counter(tuple(p["key"]) for p in row) for row in (before, after))
    return dict(lost=list((a-b).elements()), gained=list((b-a).elements()))


def counts(pairs: list, edges: list[int]) -> list[int]:
    """Count unit contributions without rounding.

    Parameters
    ----------
    pairs : list
        Pair records, including invalid masses.
    edges : list of int
        Increasing boundaries in GeV.

    Returns
    -------
    list of int
        Underflow, left-closed bins, overflow and invalid count.
    """
    values = [p["GeV"] for p in pairs if p["GeV"] is not None and math.isfinite(p["GeV"])]
    return [sum(x < edges[0] for x in values),
            *(sum(a <= x < b for x in values) for a, b in zip(edges, edges[1:])),
            sum(x >= edges[-1] for x in values), len(pairs)-len(values)]


def show(rows: list, last: int) -> bytes:
    """Print the event and pair tables and draw the corresponding spectra.

    Parameters
    ----------
    rows : list
        Verified sample in entry order.
    last : int
        Final rule index to reveal, inclusive.

    Returns
    -------
    bytes
        PNG image in memory.
    """
    fig = Figure(figsize=(10, 5), layout="constrained")
    ax = fig.subplots()
    previous, initial = [], []
    for rule in range(last+1):
        ledger, pairs = select(rows, rule)
        ordered = sorted(pairs, key=lambda p: math.inf if p["GeV"] is None else p["GeV"])
        bins = counts(pairs, list(range(30, 101, 10)))
        window = counts(pairs, [60, 120])
        events = sum(row["pairs"] > 0 for row in ledger)
        if not rule:
            initial = pairs
        print(json.dumps(dict(rule=RULES[rule], ledger=ledger, pairs=pairs,
                              events=events, total=len(pairs), spectrum=bins, window=window,
                              from_previous=changes(previous, pairs) if rule else None,
                              from_first=changes(initial, pairs),
                              sorted_keys=[p["key"] for p in ordered],
                              reordered=changes(pairs, ordered))))
        previous = pairs
        label = (f"{RULES[rule]} · {events} events · {len(pairs)} pairs · "
                 f"below 30 / ≥100 / invalid: {bins[0]} / {bins[-2]} / {bins[-1]}")
        print(label, "· 10 GeV bins [30,100)", bins[1:-2],
              "· below 60 / [60,120) / ≥120 / invalid", window)
        ax.bar([35+10*i+2.6*(rule-last/2) for i in range(7)], bins[1:-2],
               width=2.5, label=label)
    ax.set(xticks=range(30, 101, 10), xlim=(30, 100), xlabel="Dimuon mass [GeV]",
           ylabel="Unit-weight pairs per 10 GeV", ylim=(0, ax.get_ylim()[1]*1.5),
           title=f"Reconstructed pairs in {len(rows)} simulated DYJets events")
    ax.legend(loc="upper left")
    fig.supxlabel( "Lower edge included, upper excluded. Check membership in the pair table.",
             fontsize=10)
    buffer = BytesIO()
    fig.savefig(buffer, format="png")
    return buffer.getvalue()


if __name__ == "__main__":
    step = "startup"
    try:
        filename, destination = sys.argv[1:]
        data = load(Path(filename))
        step = "read verified input"
        image = show(data, 2)
        step = "built tables and figure"
        with Path(destination).open("xb") as output:
            output.write(image)
        print("Saved", destination)
    except Exception as error:
        sys.exit(f"Stopped after {step}: {error}")
