import argparse
import pprint
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.DataQuality import DataQuality
from enriched_metadata.geometadata import GeoMetadata
from enriched_metadata.TextualMetadata import TextualMetadata
from yaml import safe_load

def main(source, spec_path, geomap_path, outdir):
    config = None
    if spec_path is not None:
        with open(spec_path, "r") as f:
            config = safe_load(f)

    data_loader = DataLoader()
    data = data_loader.load(source)
    all_metadata = {}

    print(args)

    data_quality_extraction = DataQuality(data, config)
    data_quality_extraction.extract()
    all_metadata["data_quality"] = data_quality_extraction.metadata

    if args.geomap:
        geo_extraction = GeoMetadata(data, config, geomap_path)
        geo_extraction.extract()
        all_metadata["geospatial"] = geo_extraction.metadata
        geo_extraction.visualise(outdir)

    if not args.disable_text_analysis:
        text_extraction = TextualMetadata(data, config)
        text_extraction.extract()
        all_metadata["textual"] = text_extraction.metadata

    pprint.pp(all_metadata)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="main.py", description="Metadata extraction script.")
    parser.add_argument('data', help="Source data")
    parser.add_argument('--spec', help="path to specification file")
    parser.add_argument('--geomap', help="path(s) to geo mapping file", nargs='+')
    parser.add_argument('--outdir', help='path to output directory, defaults to ./', default="./")
    parser.add_argument("--disable-text-analysis", help="Disable the generation of all metadata from free text variables", action="store_true")
    args = parser.parse_args()
    main(args.data, args.spec, args.geomap, args.outdir)