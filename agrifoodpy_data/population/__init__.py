"""Food module"""

import os
import xarray as xr

available = [
    "Population_FAOSTAT",
    "UN",
    "UK_ONS",
    "UK_ONS_MYE24UK",
    "Population_FAOSTAT_FBS",
    "Population_FAOSTAT_FBS_v20230310",
    "Population_FAOSTAT_FBS_v20231027",
    "Population_FAOSTAT_FBS_v20240719",
    "Population_FAOSTAT_FBS_v20251028",
    "Population_FAOSTAT_FBS_v20261123",
    "WPP",
    "WPP_v2022",
    "WPP_v2024",
]

# Aliases for default versions of datasets
aliases = {
    "Population_FAOSTAT_FBS": "Population_FAOSTAT_FBS_v20261123",
    "WPP": "WPP_v2024"
}

data_dir = os.path.join(os.path.dirname(__file__), 'data/' )

def __getattr__(name):
    if name not in available:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}.")

    name = aliases.get(name, name)
    _data_file = f'{data_dir}{name}.nc'

    # If the file contains more than a single dataarray, then it will try
    # to load it as a dataset
    try:
        with xr.open_dataset(_data_file) as data:
            data.load()
            return data
        
    except ValueError:
        with xr.open_dataarray(_data_file) as data:
            data.load()
            return data
