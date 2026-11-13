from pathlib import Path
import pandas as pd
from shutil import copytree

THIS_SCRIPT = Path(__file__).resolve()
DATA_DIR = THIS_SCRIPT.parent.parent / "data"
EXPORTS_DIR = THIS_SCRIPT.parent.parent / "exports" / "grnlnd_2425"

if __name__ == "__main__":
    processed_data = sorted((EXPORTS_DIR / "SMP").glob("SM*"))
    expected_total = 0
    copied_total = 0
    for pit_sheet in DATA_DIR.rglob("Pit_??????_*.xlsx"):
        print(f"Working on {pit_sheet.relative_to(DATA_DIR.parent)}")  
        df = pd.read_excel(pit_sheet, sheet_name="SMP")
        pit_smp = df['File'].to_list()
        expected_total += len(pit_smp)
        print(f"{len(pit_smp)} PNT files to group")
        if len(pit_smp) < 1:
            raise FileNotFoundError("No SMP data for pit: %s" % pit_sheet)
        target_dir = EXPORTS_DIR / pit_sheet.stem
        target_dir.mkdir(exist_ok=True)
        matched_data = [
            path for path in processed_data
            if path.stem in pit_smp
        ]
        # need to make sure we get everything
        try:
            assert len(matched_data) == len(pit_smp)
        except AssertionError:
            print("Missing processed PNT:", [pnt for pnt in pit_smp if pnt not in [m.name for m in matched_data]])
        # recurisve copy
        for source in matched_data:
            target = target_dir / source.name
            if target.exists():
                continue
            _ = copytree(str(source), str(target))
            print('.', end="", flush=True)
        print("Done!")
        copied_total += len(matched_data)
    print(f"Copied {copied_total} PNT files (expected {expected_total})")
    