"""Run the original notebooks in isolation using their Python code cells."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

class NotebookTests(unittest.TestCase):
    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for folder in ("src", "data", "output"):
                (base / folder).mkdir()
            previous = Path.cwd()
            try:
                os.chdir(base / "src")
                with contextlib.redirect_stdout(io.StringIO()):
                    for path in ("01_generacion_datos.ipynb", "02_limpieza_datos.ipynb"):
                        notebook = json.loads((ROOT / "src" / path).read_text(encoding="utf-8"))
                        namespace = {}
                        for cell in notebook["cells"]:
                            if cell["cell_type"] == "code":
                                exec(compile("".join(cell["source"]), path, "exec"), namespace)
                raw = pd.read_csv(base / "data/transacciones_banco.csv")
                clean = pd.read_csv(base / "output/transacciones_limpias.csv")
                outliers = pd.read_csv(base / "output/outliers_transacciones.csv")
                self.assertLess(len(clean), len(raw))
                self.assertTrue(clean.id_transaccion.is_unique)
                self.assertTrue((clean.monto >= 0).all())
                self.assertFalse(clean.fecha.isna().any())
                self.assertTrue(set(outliers.id_transaccion).issubset(clean.id_transaccion))
            finally:
                os.chdir(previous)

if __name__ == "__main__":
    unittest.main()
