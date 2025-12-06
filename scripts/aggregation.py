
'''
Script for aggregating trip data by hour and weekday, including payment type mapping.
The aggregation includes average trip duration, fare amount, passenger count, and trip distance.
'''
import pandas as pd
import sys
sys.path += [r'\sp_challenge\scripts']
import column_names

payment_type_map = {
    0: 'Flex Fare trip',
    1: 'Credit card',
    2: 'Cash',
    3: 'No charge',
    4: 'Dispute',
    5: 'Unknown',
    6: 'Voided trip'
}

def get_payment_type(code):
    '''
    Maps payment type code to descriptive string.
    Defaults to 'Unknown' for unrecognized codes.
    '''
    return payment_type_map.get(code, payment_type_map[5])

def get_col_name(columns, feature):
    '''
    Given a list of columns and a feature name, returns the standardized column name
    '''
    try:
        possible_names = getattr(column_names, feature)
    except AttributeError:
        raise ValueError(f"Feature '{feature}' not found in column_names module.")
    
    colname = set(columns).intersection(possible_names)
    if not colname:
        raise ValueError(f"No matching column found for feature '{feature}' in DataFrame columns.")

    return colname.pop()

def aggregation_by_hour_weekday(data):
    '''
    Aggragates a single DataFrame by hour and weekday, computing average trip duration,
    fare amount, passenger count, and trip distance, grouped by payment type.
    '''

    ordered_days = ['Sunday', 'Monday','Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    # Map feature names to actual column names in the DataFrame
    column_names = {
        feature: get_col_name(data.columns, feature) 
        for feature in ['pickup', 'dropoff', 'fare_amount', 'passenger_count', 'trip_distance_miles', 'payment_type']
    }

    # Ensure datetime columns are in datetime format
    data[column_names['pickup']] = pd.to_datetime(data[column_names['pickup']])
    data[column_names['dropoff']] = pd.to_datetime(data[column_names['dropoff']])

    # Define final column names for the aggregated DataFrame
    final_column_names = {v: f'{k}_avg' for k, v in column_names.items() if k != 'payment_type'}
    final_column_names[column_names['payment_type']] = 'payment_type'

    return (
        data[column_names.values()]
        .assign(
            weekday = lambda df: df[column_names['pickup']].dt.day_name()
        )
        .assign(
            hour = lambda df: df[column_names['pickup']].dt.hour
        )
        #Average computations occurs later in this chain
        .assign(
            trip_duration_minutes_avg = lambda df: (df[column_names['dropoff']] - df[column_names['pickup']]).dt.total_seconds()/60
        )
        .drop(columns = [column_names['pickup'], column_names['dropoff']])
        .rename(columns = final_column_names)
        .groupby(['payment_type', 'weekday', 'hour']).mean()
        .reset_index()
        .assign(
            weekday = lambda df: pd.Categorical(
                values = df['weekday'],
                categories = ordered_days, 
                ordered = True
            )
        )
        .assign(
            payment_type = lambda df: pd.Categorical(
                values = df['payment_type'].map(get_payment_type),
                categories = payment_type_map.values(), 
                ordered = False
            )
        )
    )