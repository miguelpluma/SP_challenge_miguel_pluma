'''
Column name variations for different features.
This is used to standardize column names across different taxi data files.
'''

pickup = [
    'pickup_datetime',
    'tpep_pickup_datetime',
    'lpep_pickup_datetime',
    'Trip_Pickup_DateTime'
 ]

dropoff = [
    'tpep_dropoff_datetime',
    'lpep_dropoff_datetime',
    'Trip_Dropoff_DateTime',
    'dropoff_datetime'
 ]

fare_amount = ['Fare_Amt', 'fare_amount']

passenger_count = ['Passenger_Count', 'passenger_count']

trip_distance_miles = ['trip_distance', 'Trip_Distance']

payment_type = ['payment_type', 'Payment_Type']