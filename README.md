
# Connect4: Enriched Metadata

Semi-automatic methods for extracting rich metadata from restriced access data.

## Open datasets for testing

Decided to store these in `./open_data/` which is not tracked in this repository.
Choosing a different location should not be a problem, the data location should be configurable.

- [IBM wildfire dataset](https://developer.ibm.com/exchanges/data/all/spot-challenge-wildfires/): click "Get this dataset" and extract the resulting data and the zip-files contained within.
- [Open Data Scotland](https://opendata.scot): CSV files available for download
  - [Cancer Mortality](https://opendata.scot/datasets/public+health+scotland-cancer+mortality/), specifically *Mortality by Council Area*
  - [Cancer Waiting Times](https://opendata.scot/datasets/public+health+scotland-cancer+waiting+times/)
  - [A&E Attendances](https://opendata.scot/datasets/glasgow+city+council-a%2526e+attendances/), available as CSV but also GeoJSON
  - [Annual Cancer Incidence](https://opendata.scot/datasets/public+health+scotland-annual+cancer+incidence/), specifically *Incidence by Cancer Network Region*
  - [Cancer Registrations (1997 to 2009)](https://statistics.gov.scot/data/cancer-registrations)

## How to contribute

### Installation

Clone this repository.
Then, install the listed [requirements](./requirements.txt) (preferably in a virtual environment) using `pip install -r requirements.txt`. 

#### Ollama

The `TextualMetadata` methods rely on access to the Llama3 model through [Ollama](https://ollama.com/).
If you would like to use these, install Ollama server following their instructions on the [webpage](https://ollama.com/download/linux).
The code has been tested with server version 0.6.2, which can be specified (if installing on Linux) using

```
curl -fsSL https://ollama.com/install.sh | OLLAMA_VERSION=0.6.2 sh
```

Finally, start ollama by running `ollama serve`.
In a separate terminal, pull the Llama3 model using `ollama pull llama3`.

#### Verification

To verify the install, run `pytest tests/` and check that all tests pass.

### Git workflow

Pick an issue and create a draft merge request for it.
Fetch the resulting branch and commit to it locally.
When the implementation is complete and all tests pass, mark the merge request as *ready*.
Feel free to request a review or merge.

### Adding a new data source type

First, add a test for the new source type in [`test_DataLoader.py`](./tests/test_DataLoader.py).
If appropriate, adjust the `assume` statement in the `test_load_invalid` function.
It might be helpful to define the input in [`conftest.py`](./tests/conftest.py), similar to the way the `csv_file` is constructed there.
Check that the added tests fail.

In [DataLoader.py](./enriched_metadata/DataLoader.py), add the new source type to the default `self.allowed_formats`. 
Adjust `self.load()` to recognise the type of data source.
The data loading itself should take place in a private method such as `self.__read_from_file()`.
Remember to modify the type hints and docstrings of existing methods to reflect the changes.

### Adding a new metadata type

Add a new class that inherits from the [`MetadataExtraction`](./enriched_metadata/MetadataExtraction.py) class.
Next, add tests for the new class.
Check that they fail.

Implement the `extract()` method, and optionally the `visualise()` method if needed.
For an example, check [`DataQuality`](./enriched_metadata/DataQuality.py) and the respective [tests](./tests/test_DataQuality.py).

## How to run

Use [`main.py`](./main.py) to run the extraction on data:

```bash
$ python3 main.py --help
usage: main.py [-h] [--spec SPEC] [--geomap GEOMAP] data

Metadata extraction script.

positional arguments:
  data             Source data

options:
  -h, --help       show this help message and exit
  --spec SPEC      path to specification file
  --geomap GEOMAP  path to geo mapping file
```

### Example: Cancer registrations

To run the extraction on the open cancer registrations dataset listed above:

```sh
$ python3 main.py open_data/cancer_registrations.csv
{'data_quality': {'missing': {'FeatureCode': 0,
                              'FeatureName': 0,
                              'FeatureType': 0,
                              'DateCode': 0,
                              'Measurement': 0,
                              'Units': 0,
                              'Value': 0,
                              'Cancer Type': 0,
                              'Gender': 0},
                  'completeness': {'FeatureCode': 100.0,
                                   'FeatureName': 100.0,
                                   'FeatureType': 100.0,
                                   'DateCode': 100.0,
                                   'Measurement': 100.0,
                                   'Units': 100.0,
                                   'Value': 100.0,
                                   'Cancer Type': 100.0,
                                   'Gender': 100.0}}}
```

To run it with a specification file such as `open_data/specs/spec_cancer_registrations.yml`

```yaml
variables:
  - "Cancer Type"
  - "FeatureCode"
  - "Gender"

metadata:
  DataQuality:
    variables:
      - "Cancer Type"
      - "Gender"
```

run 

```sh
$ python3 main.py open_data/cancer_registrations.csv --spec open_data/specs/spec_cancer_registrations.yml 
{'data_quality': {'missing': {'Cancer Type': 0, 'Gender': 0},
                  'completeness': {'Cancer Type': 100.0, 'Gender': 100.0}}}
```

More examples are provided on the wiki pages.

## Acknowledgements

Connect 4 is a one-year project funded by the Economic and Social Research Council, under the “Future data services: pilots to enhance data services for the future” programme (ES/Z502972/1). It is led by [EPCC](https://www.epcc.ed.ac.uk/) at the University of Edinburgh with partners [Research Data Scotland](https://www.researchdata.scot/), the [Office for National Statistics](https://www.ons.gov.uk/aboutus/whatwedo/statistics/requestingstatistics/secureresearchservice), [Public Health Scotland](https://publichealthscotland.scot/services/data-research-and-innovation-services/) and [National Records of Scotland](https://www.nrscotland.gov.uk/).
