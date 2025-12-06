import os
import calendar
import pandas as pd
import sys
sys.path += [r'\sp_challenge\scripts']
import data_load
import aggregation
from data_download import inputs
from itertools import product


def processing():
    # Generate all year, month, taxi_type combinations
    tuples = product(
        #inputs['years'],
        #list(range(1, 13)),
        [2019],
        [1,2],
        inputs['taxy_types']
    )

    processed_dfs = {}
    for year, month, taxi_type in tuples:
        file_name = data_load.utils.get_file_name(year, month, taxi_type)
        file_path = os.path.join(
            inputs['output_directory'], 
            f'tlc_data_{year}',
            file_name
        )

        if not os.path.exists(file_path):
            print(f'File {file_name} does not exist. Skipping...')
            continue
        
        try:
            df = data_load.load_file(year, month, taxi_type)
            print('Processing file:', file_name)
        except:
            print(f'Error loading file {file_path}. Skipping...')
            continue

        try:
            # Process and aggregate data
            date_stamp = pd.to_datetime(f'{year}-{month:02d}-01')
            processed_dfs[date_stamp, taxi_type] = aggregation.aggregation_by_hour_weekday(df)
        
        except:
            # Error during processing
            print(f'Error processing file {file_name}. Skipping...')
            continue

    return (
        pd.concat(processed_dfs)
        .reset_index()
        .rename(columns={'level_0': 'date', 'level_1': 'taxi_type'})
        .assign(
            date = lambda df: pd.to_datetime(df['date']),
        )
        .assign(
            taxi_type = lambda df: pd.Categorical(
                df['taxi_type'], 
                categories=inputs['taxy_types'],
                ordered=False
            ),
        )
    )

    

