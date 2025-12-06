import pandas as pd

def aggregation_by_hour_weekday(data):
    ordered_days = ['Sunday', 'Monday','Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    return (
        data[['Trip_Pickup_DateTime', 'Trip_Dropoff_DateTime']]
        .assign(
            day = lambda df: pd.Categorical(
                values = df.Trip_Pickup_DateTime.dt.day_name(),
                categories = ordered_days, 
                ordered = True
            )
        )
        .assign(
            hour = lambda df: df.Trip_Pickup_DateTime.dt.hour
        )
        .assign(
            trip_duration_min = lambda df: (df.Trip_Dropoff_DateTime - df.Trip_Pickup_DateTime).dt.total_seconds()/60
        )
        .drop(columns = ['Trip_Pickup_DateTime', 'Trip_Dropoff_DateTime'])
    )