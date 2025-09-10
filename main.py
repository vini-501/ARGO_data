import pandas as pd

# Load the index file (it's comma separated with a header)
index_file = "ar_index_global_prof.txt"
df = pd.read_csv(index_file, skiprows=1)

# Rename columns for consistency
df.columns = ["file", "date", "lat", "lon", "ocean", "profiler_type", "institution", "date_update"]

# Filter for Indian Ocean region
indian_ocean = df[
    (df["lon"] >= 20) & (df["lon"] <= 120) &
    (df["lat"] >= -40) & (df["lat"] <= 30)
]

print(indian_ocean.head())

# Save list of float paths to download
indian_ocean["file"].to_csv("indian_ocean_floats.txt", index=False)
# Title : Profile directory file of the Argo Global Data Assembly Center
# Description : The directory file describes all individual profile files of the argo GDAC ftp site.
# Project : ARGO
# Format version : 2.0
# Date of update : 20250908052456
# FTP root number 1 : ftp://ftp.ifremer.fr/ifremer/argo/dac
# FTP root number 2 : ftp://usgodae.org/pub/outgoing/argo/dac
# GDAC node : CORIOLIS