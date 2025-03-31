from pathlib import Path
from enriched_metadata.MetadataExtraction import MetadataExtraction

from ollama import chat
from ollama import ChatResponse
from pydantic import BaseModel

import pandas as pd
import json
class GeneralCategories(BaseModel):
    categories: list[str]

class TextualMetadata(MetadataExtraction):

    def __init__(self, data, config = None):
        """Load configurations.

        Args:
            data (pd.DataFrame | gpd.GeoDataFrame): source data loaded into appropriate data frame
            config (dict, optional): configuration of variables. Defaults to None.
        """
        super().__init__(data, config)
        self.context_length = 2048  # length of LLM prompt context (i.e. maximum number of tokens that can be submitted)
        if config is not None:
            try:
                self.context_length = config["metadata"]["TextualMetadata"]["context_length"]
            except KeyError:
                pass

    def extract(self):
        """Derive metadata from textual features:
        - categories: List of categories the data can be mapped to
        """
        self.__extract_categories()

    def __extract_categories(self):
        """Using prompting, extract categories that the textual data can be transformed to."""
        # construct prompt
        instruction_message = "You are a data analyst. Your task is to summarise data columns with many categories into at most 20 general categories."
        examples_message = "For example, if you have a column with many different job titles, you could summarise them into 'Software Engineer, Project Manager, Researcher."
        format_message = "You receive as <input> a list of comma-separated data entries. You produce as <output> a comma-separated list of general categories that the data entries can be mapped to."

        categories = {}
        for col in self.data.columns:
            input_message = "<input>: " + str(self.data[col].dropna().tolist())
            response: ChatResponse = chat(
                model='llama3',
                format=GeneralCategories.model_json_schema(),
                messages=[
                    {
                      'role': 'system',
                      'content': "\n".join([instruction_message, examples_message, format_message]),
                    },
                    {
                      'role': 'user',
                      'content': input_message,
                    },
                  ],
                options={'num_ctx': self.context_length}
            )
            # check if prompt was truncated
            if response.prompt_eval_count == self.context_length:
                print("WARNING: Prompt was likely truncated (processed token number is equal to maximum).")
            categories[col] = json.loads(response.message.content)["categories"]
        self.metadata["categories"] = pd.DataFrame(categories)

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        return super().visualise(outdir)