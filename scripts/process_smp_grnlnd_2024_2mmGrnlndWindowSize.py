from pathlib import Path
import snowmicropyn as smp
import matplotlib.pyplot as plt
from json import dumps

THIS_SCRIPT = Path(__file__).resolve()
DATA_PATH = THIS_SCRIPT.parent.parent / "Data" / "2024" / "SMP"
EXPORT_PATH = THIS_SCRIPT.parent.parent / "exports_2mm"
GEOJSON_DUMP = THIS_SCRIPT.parent / "Greenland_2024.geojson"
EXPORT_PATH.mkdir(exist_ok=True)

if __name__ == "__main__":
    features = []
    for pnt in DATA_PATH.rglob('*.pnt'):
        print(f"Processing {pnt.parent.name}/{pnt.name}")
        profile_path = EXPORT_PATH / pnt.parent.name / pnt.stem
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
        # export with Greenland all3 b
        grnlnd_all3b_csv = profile_path / f'{pnt.stem}_Grnlnd_All3_b.csv'
        if not grnlnd_all3b_csv.exists():
            profile.export_derivatives(file=grnlnd_all3b_csv, parameterization='Gall2024b')
        # export with Greenland NasaEast b
        grnlnd_neb_csv = profile_path / f'{pnt.stem}_Grnlnd_NasaEast_b.csv'
        if not grnlnd_neb_csv.exists():
            profile.export_derivatives(file=grnlnd_neb_csv, parameterization='Gne2024b')
        # export with Greenland EastGRIP b
        grnlnd_egb_csv = profile_path / f'{pnt.stem}_Grnlnd_EastGRIP_b.csv'
        if not grnlnd_egb_csv.exists():
            profile.export_derivatives(file=grnlnd_egb_csv, parameterization='Geg2024b')
        # export with Greenland Tunu b
        grnlnd_tub_csv = profile_path / f'{pnt.stem}_Grnlnd_Tunu_b.csv'
        if not grnlnd_tub_csv.exists():
            profile.export_derivatives(file=grnlnd_tub_csv, parameterization='Gtu2024b')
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