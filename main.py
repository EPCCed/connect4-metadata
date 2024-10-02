import argparse
import pprint
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.DataQuality import DataQuality

def main(data, spec_path):
    data_loader = DataLoader()
    all_metadata = {}

    data_quality_extraction = DataQuality(data_loader, data, spec_path)
    data_quality_extraction.extract()
    all_metadata["data_quality"] = data_quality_extraction.metadata

    pprint.pp(all_metadata)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="main.py", description="Metadata extraction script.")
    parser.add_argument('data', help="Source data")
    parser.add_argument('--spec', help="path to specification file")
    args = parser.parse_args()
    main(args.data, args.spec)