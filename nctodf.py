import xarray as xr
import pandas as pd

# Path to your NetCDF file
nc_path = r"indian_ocean_nc\1900042\D1900042_116.nc"

# Open dataset
ds = xr.open_dataset(nc_path)

# Convert to Pandas DataFrame
df = ds.to_dataframe().reset_index()

# Save to CSV
csv_path = nc_path.replace(".nc", ".csv")
df.to_csv(csv_path, index=False)

print(f"✅ Converted {nc_path} -> {csv_path}")
print(df.head())
