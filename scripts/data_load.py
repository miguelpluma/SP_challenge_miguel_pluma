'''
This script contains functions to load the downloaded TLC data.

It is is assumed that the data is contained in the

    .\sp_challenge\downloaded_data

directory.
'''
import os
import calendar
import pandas as pd
import dask.dataframe as dd
import utils
from data_download import inputs
from typing import Union

def load_file(YEAR: int, MONTH: Union[int, str], TAXI_TYPE: str,
              with_dask: bool = False) -> Union[pd.DataFrame, dd.DataFrame]:
    # Normalize month input
    month_str = utils.normalize_month_input(MONTH)
    
    if not month_str:
        raise ValueError(
            f"Invalid month format: {MONTH}. Expected int 1-12, '01'-'12', or month name."
            )
        
    #Get filename
    file_name = utils.get_file_name(YEAR, month_str, TAXI_TYPE)
    
    #Get life path
    file_path = output_dir = os.path.join(
        inputs['output_directory'], 
        f'tlc_data_{YEAR}',
        file_name
    )
    
    if with_dask:
        return dd.read_parquet(file_path)
    else:
        return pd.read_parquet(file_path)