"""Run with isolated Python beside l1.py."""

import importlib.util
import math
from pathlib import Path

spec = importlib.util.spec_from_file_location("lesson", Path(__file__).with_name("l1.py"))
lesson = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lesson)

if __name__ == "__main__":
    events = [((1, 2, n), [dict(charge=s, pt=0, eta=0, phi=0, mass=40) for s in signs])
              for n, signs in enumerate(((1, 1), (-1, -1), (1, 1, -1)))]
    results = [lesson.select(events, i) for i in range(3)]
    assert [len(p) for _, p in results] == [2, 0, 2]
    assert [sum(x["pairs"] > 0 for x in rows) for rows, _ in results] == [2, 0, 1]
    first, _, last = [p for _, p in results]
    assert [p["key"][-2:] for p in last] == [(0, 2), (1, 2)]
    assert lesson.counts(first, [80, 90]) == lesson.counts(last, [80, 90]) == [0, 2, 0, 0]
    assert lesson.changes(first, last) == dict(lost=[p["key"] for p in first],
                                               gained=[p["key"] for p in last])
    assert lesson.changes(first, first[::-1]) == dict(lost=[], gained=[])
    assert lesson.changes(first*2, first)["lost"] == [p["key"] for p in first]
    _, twins = lesson.select(events[:1]*2, 0)
    assert twins[0]["key"] != twins[1]["key"]
    assert twins[1]["key"][3:6] == (lesson.DIGEST, "Events", 1)
    values = [dict(GeV=x) for x in (29, 30, 60, 100, 120, None, math.nan, math.inf)]
    assert lesson.counts(values, [30, 60, 100, 120]) == [1, 1, 1, 1, 1, 3]
    assert lesson.counts(values, [60, 120]) == [2, 2, 1, 3]
    for pt, phi, mass in ((3, 0, 4), (3, math.pi, 4)):
        events[0][1][int(phi > 0)].update(pt=pt, phi=phi, mass=mass)
    assert lesson.select(events[:1], 0)[1][0]["GeV"] == 10
    print("Artificial event, identity, boundary and mass checks passed.")
