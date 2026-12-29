from pathlib import Path
import csv

expected = {"IN": {"J1.1", "R1.1"}, "OUT": {"R1.2", "C1.1", "J2.1"},
            "GND": {"J1.2", "C1.2", "J2.2"}}
with Path(__file__).with_name("nets.csv").open() as source:
    rows = list(csv.reader(source))[1:]
assert len(rows) == len(expected)
seen = set()
for net, *pads in rows:
    pads = [pad for pad in pads if pad]
    assert net not in seen and len(pads) == len(set(pads))
    assert set(pads) == expected[net]
    seen.add(net)
assert seen == set(expected)
print("3 nets, 8 pads match the RC design")
