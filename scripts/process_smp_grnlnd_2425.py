from pathlib import Path
import snowmicropyn as smp
import matplotlib.pyplot as plt
from json import dumps

THIS_SCRIPT = Path(__file__).resolve()
DATA_PATH = THIS_SCRIPT.parent.parent / "Data"
EXPORT_PATH = THIS_SCRIPT.parent.parent / "exports"
GEOJSON_DUMP = THIS_SCRIPT.parent / "Greenland_2425.geojson"
EXPORT_PATH.mkdir(exist_ok=True)

if __name__ == "__main__":
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"No data in {DATA_PATH}")
    features = []
    smp_files = sorted((DATA_PATH / "2024" / "SMP").rglob("*.pnt")) + sorted((DATA_PATH / "2025" / "SMP").rglob("*.pnt"))
    if len(smp_files) > len(list(set([x.stem for x in smp_files]))):
        raise ValueError("Duplicate SMP filenames detected")
    for pnt in smp_files:
        print(f"Processing {pnt.parent.name}/{pnt.name}")
        profile_path = EXPORT_PATH / "grnlnd_2425" / pnt.parent.name / pnt.stem
        profile_path.mkdir(exist_ok=True, parents=True)
        profile = smp.Profile.load(pnt)
        # export samples and metadata
        samples_csv = profile_path / f'{pnt.stem}_samples.csv'
        if not samples_csv.exists():
            profile.export_samples(file=samples_csv)
        # export with Proksch 2015 parameterization
        proksh15_csv = profile_path / f'{pnt.stem}_Proksch2015.csv'
        if not proksh15_csv.exists():
            profile.export_derivatives(proksh15_csv, parameterization='P2015')
        # export with Calonne/Richter 2020 parameterization
        calonnerichter20_csv = profile_path / f'{pnt.stem}_CalonneRichter2020.csv'
        if not calonnerichter20_csv.exists():
            profile.export_derivatives(file=calonnerichter20_csv, parameterization='CR2020')
        # export with King 2020a
        king20a_csv = profile_path / f'{pnt.stem}_King2020a.csv'
        if not king20a_csv.exists():
            profile.export_derivatives(file=king20a_csv, parameterization='K2020a')
        # export with King 2020b
        king20b_csv = profile_path / f'{pnt.stem}_King2020b.csv'
        if not king20b_csv.exists():
            profile.export_derivatives(file=king20b_csv, parameterization='K2020b')
        # export with Greenland 2024
        grnlnd_2024_csv = profile_path / f'{pnt.stem}_Grnlnd_2024.csv'
        if not grnlnd_2024_csv.exists():
            profile.export_derivatives(file=grnlnd_2024_csv, parameterization='G2024')
        # export with Montpetit 2024
        montpetit_2024_csv = profile_path / f'{pnt.stem}_Montpetit_2024.csv'
        if not montpetit_2024_csv.exists():
            profile.export_derivatives(file=montpetit_2024_csv, parameterization='M2024')
        # export with Greenland 2025
        grnlnd_2025_csv = profile_path / f'{pnt.stem}_Grnlnd_2025.csv'
        if not grnlnd_2025_csv.exists():
            profile.export_derivatives(file=grnlnd_2025_csv, parameterization='G2025')
        # export with Greenland 2026
        grnlnd_2026_csv = profile_path / f'{pnt.stem}_Grnlnd_2026.csv'
        if not grnlnd_2026_csv.exists():
            profile.export_derivatives(file=grnlnd_2026_csv, parameterization='G2026')             
        # plot a profile
        plot = profile_path / f'{pnt.stem}_profile.png'
        if not plot.exists():
            fig, ax = plt.subplots()
            ax.plot(profile.samples.force, profile.samples.distance)
            ax.set_title(profile.name)
            ax.set_xlabel('Force [N]')
            ax.set_ylabel('Depth [mm]')
            ax.invert_yaxis()
            fig.tight_layout()
            fig.savefig(plot, dpi=150)
            plt.close(fig)
        # geo stuff
        feature = {
            "type": "Feature",
            "properties": {
                "id": profile.name
            },
            "geometry": {
                # lon/lat is preferred
                "coordinates": profile.coordinates[::-1],
                "type": "Point"
            }
        }
        features.append(feature)
    # make geojson
    fc = {
        "type": "FeatureCollection",
        "features": features
    }
    with GEOJSON_DUMP.open('w') as f:
        f.write(dumps(fc))