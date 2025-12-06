'''
Modude used to download the TLC data
'''

import os
import requests
import time
import pandas as pd
import calendar
from itertools import product
from utils import get_file_name

inputs = dict(
    output_directory = r'D:\sp_challenge\downloaded_data',
    base_url = 'https://d37ci6vzurychx.cloudfront.net/trip-data',
    years = [str(y) for y in range(2009, 2026)],
    taxy_types = ['yellow', 'green']
)

def download_data(YEAR: int, TAXI_TYPE: str) -> int:
    '''
    Downloads and stores TLC data.
    
    Returns 0 in case no data is available (for instance, green taxis before 2013), else return 1.
    '''
    # Green Taxis started in 2013
    if TAXI_TYPE == 'green' and int(YEAR) < 2013:
        return 0
    
    #Set output directory name
    output_dir = os.path.join(inputs['output_directory'], f'tlc_data_{YEAR}')

    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f'Created directory: {output_dir}')

    # Loop through months 1 to 12
    base_url = inputs['base_url']
    for month in range(1, 13):
        file_name = get_file_name(YEAR, month, TAXI_TYPE)
        url = f'{base_url}/{file_name}'
        output_path = os.path.join(output_dir, file_name)

        # Check if file already exists to avoid re-downloading
        if os.path.exists(output_path):
            print(f'File {file_name} already exists. Skipping...')
            continue

        print(f'[{month}/12] Downloading {file_name}...')
        
        try:
            # Stream the download to handle large files efficiently
            response = requests.get(url, stream=True)
            response.raise_for_status() # Raises an error for broken links (404/500)

            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print(f'Successfully saved to {output_path}')

        except requests.exceptions.HTTPError as e:
            print(f'HTTP Error for {file_name}: {e}')
        except Exception as e:
            print(f'An error occurred while downloading {file_name}: {e}')
        
        # small pause to be polite to the server
        time.sleep(1)

    print(f'\nDownload process for {YEAR} and taxy type {TAXI_TYPE} complete.')
    return 1

def download():
    tuples = product(
        inputs['years'],
        inputs['taxy_types']
    )
    for YEAR, TAXI_TYPE in tuples:
        status = download_data(YEAR, TAXI_TYPE)
        
if __name__ == '__main__':
    download()
            