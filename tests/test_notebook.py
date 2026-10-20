from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent


def test_notebook_exists():
    notebook_path = ROOT_DIR / "Notebook.ipynb"
    assert notebook_path.exists(), f"Notebook file does not exist at {notebook_path}"
