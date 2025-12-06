'''
Common functions to be used in all scripts.
'''
import calendar

def get_file_name(year, month, taxy_type):
    '''Define the format for the downloaded files'''
    month_str = normalize_month_input(month)
    return f'{taxy_type}_tripdata_{year}-{month_str}.parquet'

def normalize_month_input(month):
    # Normalize month input
    month_str = ''
    if isinstance(month, int):
        if 1 <= month <= 12:
            month_str = f'{month:02d}'
    elif isinstance(month, str):
        if month.isdigit():
            val = int(month)
            if 1 <= val <= 12:
                month_str = f'{val:02d}'
        else:
            # Handle month names (lowercase)
            month_lower = month.lower()
            # Create mapping of lowercase month name to zero-padded number
            # calendar.month_name[1] is 'January'
            month_map = {name.lower(): f'{i:02d}' for i, name in enumerate(calendar.month_name) if name}
            if month_lower in month_map:
                month_str = month_map[month_lower]
                
    return month_str