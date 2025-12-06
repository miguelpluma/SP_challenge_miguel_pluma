
import pandas as pd
import sys
sys.path += [r'\sp_challenge\scripts']
import column_names

def aggregation_by_hour_weekday(data):
    ordered_days = ['Sunday', 'Monday','Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    pickup_col = (
        set(data.columns)
        .intersection(column_names.pickup)
        .pop()
    )

    dropoff_col = (
        set(data.columns)
        .intersection(column_names.dropoff)
        .pop()
    )

    print('pickup_col:', pickup_col, ' - ', type(pickup_col))
    print('dropoff_col:', dropoff_col, ' - ', type(dropoff_col))

    return (
        data[[pickup_col, dropoff_col]]
        .assign(
            day = lambda df: pd.Categorical(
                values = df[pickup_col].dt.day_name(),
                categories = ordered_days, 
                ordered = True
            )
        )
        .assign(
            hour = lambda df: df[pickup_col].dt.hour
        )
        .assign(
            trip_duration_min = lambda df: (df[dropoff_col] - df[pickup_col]).dt.total_seconds()/60
        )
        .drop(columns = [pickup_col, dropoff_col])
    )