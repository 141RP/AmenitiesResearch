"""Draw every chart: python scripts/run_all.py   (or only some: python scripts/run_all.py 3 15)"""
import runpy
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
wanted = {int(n) for n in sys.argv[1:]}
for script in sorted(here.glob("chart_*.py")):
    if not wanted or int(script.name.split("_")[1]) in wanted:
        runpy.run_path(str(script), run_name="__main__")
