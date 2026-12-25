"""Execute the academic notebooks as a repeatable CLI without Jupyter."""
import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(destination):
    destination = Path(destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        workspace = Path(tmp)
        for folder in ("src", "data", "output"):
            (workspace / folder).mkdir()
        previous = Path.cwd()
        try:
            os.chdir(workspace / "src")
            for notebook in ("01_generacion_datos.ipynb", "02_limpieza_datos.ipynb"):
                cells = json.loads((ROOT / "src" / notebook).read_text(encoding="utf-8"))["cells"]
                namespace = {"__name__": "__main__"}
                for cell in cells:
                    if cell["cell_type"] == "code":
                        exec(compile("".join(cell["source"]), notebook, "exec"), namespace)
            for filename in ("transacciones_limpias.csv", "outliers_transacciones.csv"):
                shutil.copyfile(workspace / "output" / filename, destination / filename)
        finally:
            os.chdir(previous)
    print(f"Results: {destination}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="output")
    run(parser.parse_args().output)
