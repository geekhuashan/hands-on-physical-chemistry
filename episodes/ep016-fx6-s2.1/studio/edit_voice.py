"""Use the same sample-accurate WAV editor as EP013, with this episode's local release contract."""

from pathlib import Path
import runpy

if __name__ == "__main__":
    editor = Path(__file__).resolve().parents[2] / "ep013-fx6-s1.9" / "studio" / "edit_voice.py"
    runpy.run_path(str(editor), run_name="__main__")
