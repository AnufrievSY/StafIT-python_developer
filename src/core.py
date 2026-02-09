import csv
from collections import defaultdict
from tabulate import tabulate


def average_gdp(files: list[str]):
    data = defaultdict(list)
    for fp in files:
        with open(fp, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for r in reader:
                data[r['country']].append(float(r['gdp']))

    gdp = [(idx+1, k, sum(v)/len(v)) for idx, (k, v) in enumerate(data.items())]
    sorted(gdp, key=lambda x: x[1], reverse=True)

    print(
        tabulate(
            gdp,
            headers=["Country", "Average GDP"],
            tablefmt="github",
            floatfmt=".2f",
        )
    )