# Data Directory

Place input datasets in this folder.

For this notebook, the expected file is:

- `Buchan_Daily_Production_Data.csv`

The notebook will first look for:

1. `BUCHAN_DATA_PATH` environment variable
2. `data/Buchan_Daily_Production_Data.csv`
3. `../Datasets/Buchan_Daily_Production_Data.csv` (legacy fallback)

Do not commit proprietary production data to public repositories unless cleared for release.
