import argparse
import pprint
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.DataQuality import DataQuality
from enriched_metadata.GeoMetadata import GeoMetadata

def main(data, spec_path, geomap_path):
    data_loader = DataLoader()
    all_metadata = {}

    data_quality_extraction = DataQuality(data_loader, data, spec_path)
    data_quality_extraction.extract()
    all_metadata["data_quality"] = data_quality_extraction.metadata

    geo_extraction = GeoMetadata(data_loader, data, spec_path, geomap_path)

    pprint.pp(all_metadata)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="main.py", description="Metadata extraction script.")
    parser.add_argument('data', help="Source data")
    parser.add_argument('--spec', help="path to specification file")
    parser.add_argument('--geomap', help="path to geo mapping file")
    args = parser.parse_args()
    main(args.data, args.spec, args.geomap)