"""Rejection tests for both the occupation witness and switch identities."""

import json
from verify import check, enclosures, need
from algebra import B, D, switch, w


def reject(data, values):
    try:
        check(data, values)
    except ValueError:
        return
    raise RuntimeError("false witness accepted")


if __name__ == "__main__":
    with open("occupations.json") as f:
        data = json.load(f)
    values = enclosures()[1]
    for bad in [
        None,
        {},
        [],
        data[:-1],
        data + [0],
        [True] + data[1:],
        [1e10] + data[1:],
    ]:
        reject(bad, values)
    for j in range(len(data)):
        d = data.copy()
        d[j] -= 2
        reject(d, values)
    for i in range(2):
        for j in range(2):
            bad = B.copy()
            bad[i, j] = -bad[i, j]
            need(not switch(bad))
    for bad in [D, B.subs(w, 1 / w), B.subs(w, w**2), B * D]:
        need(not switch(bad))
    print("24 invalid occupation files and 8 altered switches rejected")
