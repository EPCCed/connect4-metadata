from pathlib import Path
from enriched_metadata.MetadataExtraction import MetadataExtraction

class TextualMetadata(MetadataExtraction):
    def extract(self):
        """Derive metadata from textual features:
        - categories: List of categories the data can be mapped to
        """
        self.__extract_categories()

    def __extract_categories(self):
        """Using prompting, extract categories that the textual data can be transformed to."""
        categories = None # Placeholder for actual implementation
        self.metadata["categories"] = categories

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        return super().visualise(outdir)