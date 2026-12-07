# ---------------------------------------------------------------------------
# Index description (from Step 1 of our notebook)
# ---------------------------------------------------------------------------
# The target users for our threat index are citizens in Southern California. Our model aims to predict severe air quality events from wildfire smoke in metropolitan areas of Southern California, allowing citizens to understand health risks even if they are not directly impacted by fires themselves. Our scale is from 0-100 with 100 indicating dangerous air quality conditions from smoke and 0 representing unimpacted areas.
#
# Severity = 0.5(Smoke) + 0.15(Wind) + 0.15(Wind Direction) + 0.1(Vertical Velocity) + 0.1(-Precipitation)
#
# All variables are normalized on a 0-100 scale before being used in the severity calculation.

from pathlib import Path
import numpy as np
import xarray as xr
import matplotlib
matplotlib.use("Agg")  # headless terminal / cron backend
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import pandas as pd
from matplotlib.colors import ListedColormap

# ---------------------------------------------------------------------------
# Configuration and paths
# ---------------------------------------------------------------------------
DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "primary_event.nc"  # saved MS1 case
OUTPUT_DIR = Path("website/images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
assert DATA_FILE.is_file(), f"Saved case not found: {DATA_FILE}"
ds = xr.open_dataset(DATA_FILE)

LEAD_DIM = "step"

# ---------------------------------------------------------------------------
# Step 2: variable extraction and unit conversion
# ---------------------------------------------------------------------------
u10 = ds['u10']
v10 = ds['v10']
ds['wind_speed'] = np.sqrt(np.square(u10) + np.square(v10))
ds['wind_speed_kt'] = ds['wind_speed']*1.94
ds['wind_direction'] = (270 - np.degrees(np.arctan2(v10, u10))) % 360

#ds['value'] = ds['value'].where(ds['value'] != -1, 0) #removes the -1 value and replaces it with a zero

#ds['massden'] = ds['value']
ds['vertical_vel'] = ds['wz']
ds['precip'] = ds['tp']

ds['wind_speed_kt'] = ds['wind_speed']*1.94
ds['vertical_vel_kt'] = ds['vertical_vel']*1.94

INPUT_NAMES = ["massden", "wind_speed_kt", "wind_direction", "vertical_vel_kt", "precip"]

index_colors = [ "white","#FFCCCC","#FF9999","#FF6666","#E60000","#800000"]
index_cmap = ListedColormap(index_colors)


# ---------------------------------------------------------------------------
# Step 2: index function
# ---------------------------------------------------------------------------
def calculate_index(smoke, wind_speed, wind_direction, vvel, precip):

    wdir_mask_positive = (wind_direction >= 270) | (wind_direction <= 90)
    wdir_mask_negative = (wind_direction >= 90) & (wind_direction < 270)

    def safe_norm_max(arr):
        mx = np.nanmax(arr)
        if mx == 0 or np.isnan(mx):
            return np.zeros_like(arr, dtype=float)
        return (arr / mx) * 100

    def safe_norm_minmax(arr):
        mn, mx = np.nanmin(arr), np.nanmax(arr)
        rng = mx - mn
        if rng == 0 or np.isnan(rng):
            return np.zeros_like(arr, dtype=float)
        return ((arr - mn) / rng) * 100

    smoke_contribution  = safe_norm_max(smoke)
    wsp_contribution    = safe_norm_max(wind_speed)
    vvel_contribution   = safe_norm_minmax(vvel)
    precip_contribution = safe_norm_max(precip)

    wdir_contribution = np.where(
        wdir_mask_positive, 100,
        np.where(wdir_mask_negative, 0, np.nan)
    )

    index = (
        0.5  * smoke_contribution +
        0.15 * wsp_contribution +
        0.15 * wdir_contribution +
        0.1  * vvel_contribution +
        0.1  * (100 - precip_contribution)
    )

    return index


# ---------------------------------------------------------------------------
# Step 5: map function (single-panel index map)
# ---------------------------------------------------------------------------
def create_index_map(frame, output_file, hour):
    valid_time = frame["valid_time"].values

    arrays = [frame[name].values for name in INPUT_NAMES]
    wildfire_index = calculate_index(*arrays)

    fig, ax = plt.subplots(figsize=(10, 8),subplot_kw={"projection": ccrs.PlateCarree()})
    plot = ax.pcolormesh(frame["longitude"], frame["latitude"], wildfire_index, cmap=index_cmap, vmin=0, vmax=100, transform=ccrs.PlateCarree())

    ax.coastlines()
    ax.add_feature(cfeature.BORDERS, linestyle=":")
    ax.add_feature(cfeature.STATES, linestyle=":")
    ax.set_extent([-121, -115, 32, 36], crs=ccrs.PlateCarree())
    fig.colorbar(plot, ax=ax, label="Wildfire Threat Index (0–100)", shrink=1, orientation="horizontal", location="bottom", pad=0.08,)
    ax.set_title(f"Wildfire Threat Index | Forecast Hour {hour:03d}\n" f"Valid: {valid_time}")

    fig.savefig(output_file, dpi=150, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Loop through the real forecast times in the file
# ---------------------------------------------------------------------------
for i in range(ds.sizes[LEAD_DIM]):
    frame = ds.isel({LEAD_DIM: i})
    hour = int(frame[LEAD_DIM].values / np.timedelta64(1, "h"))
    file = OUTPUT_DIR / f"threat_{hour:03d}.png"
    create_index_map(frame, file, hour)
    print(f"Saved {file}")
ds.close()