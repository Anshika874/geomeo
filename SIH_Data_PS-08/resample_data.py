import pandas as pd
import numpy as np

# Read the MEO data
meo_df = pd.read_csv('MEO_merged.csv')
meo_df['utc_time'] = pd.to_datetime(meo_df['utc_time'])
meo_df = meo_df.set_index('utc_time')

# Clean up column names (remove extra spaces)
meo_df.columns = meo_df.columns.str.strip()

# Resample MEO data to 15-minute intervals using linear interpolation
meo_resampled = meo_df.resample('15T').mean()
meo_resampled = meo_resampled.interpolate(method='linear')

# Read the GEO data
geo_df = pd.read_csv('DATA_GEO_Train.csv')
geo_df['utc_time'] = pd.to_datetime(geo_df['utc_time'])
geo_df = geo_df.set_index('utc_time')

# Resample GEO data to 15-minute intervals using linear interpolation
geo_resampled = geo_df.resample('15T').mean()
geo_resampled = geo_resampled.interpolate(method='linear')

# Save the resampled data to new CSV files
meo_resampled.to_csv('MEO_merged_15min.csv')
geo_resampled.to_csv('DATA_GEO_Train_15min.csv')

print("Resampling complete. Files saved as:")
print("- MEO_merged_15min.csv")
print("- DATA_GEO_Train_15min.csv")
