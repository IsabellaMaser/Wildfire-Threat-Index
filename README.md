# Southern California Wildfire Smoke Threat Index

An air quality threat index designed to help Southern California residents assess health risks from wildfire smoke, focusing on the **Palisades Fire (January 8, 2025, 00Z – January 31, 2025, 00Z)**. 

Wildfires and smoke have harmful effects on health due to the fine particulate matter, hazardous gases, and chemicals found within smoke. This can cause respiratory issues, cardiovascular stress, and fatigue, along with long term effects such as lung disease or cancer.

## Threat Index Scale (0–100)

| Score Range | Air Quality Status | Public Health Impact |
| :--- | :--- | :--- |
| **Low (Near 0)** | Good / Unimpacted | Safe conditions for everyone, including sensitive groups. |
| **High (Near 100)** | Dangerous | Unsafe air quality conditions due to heavy wildfire smoke. |

---

## Input Variables & Methodology

All meteorological and air quality inputs are normalized to a **0–100 scale** using min-max scaling before weighting is applied:

* **Smoke Mass Density ($\mu\text{g/m}^3$):** Weighted highest because fine particulate matter has the most direct impact on human health.
* **Surface Wind Speed ($\text{mph}$) & Direction ($\text{degrees}$):** Weighted second highest to model smoke transport. Higher wind speeds in specific directions push smoke into populated areas more quickly, while winds blowing away from the greater Los Angeles region reduce local risk.
* **Vertical Velocity ($\text{mph}$) & Precipitation ($\text{inches}$):** Weighted lower because values remain low across most of the region. Drier air keeps hazardous particles suspended longer, prolonging poor air quality.

### Severity Formula

$$Severity = 0.5(Smoke) + 0.15(Wind) + 0.15(Wind Direction) + 0.1(Vertical Velocity) + 0.1(-Precipitation)$$

---

## Limitations & Uncertainties

This index carries several limitations and uncertainties that can lead to false alarms or data gaps. Because the model relies on meteorological conditions, days with low precipitation, high vertical velocity, and strong winds blowing toward populated areas can trigger a high-risk alert even when minimal smoke is actually present. Additionally, the index assumes that higher wind speeds in specific directions will transport smoke into populated regions, which can create false alarms when strong winds instead disperse and clear smoke out of an area more quickly. Finally, missing meteorological or air quality observations on certain days must be filtered out before the index can be calculated and displayed, introducing potential gaps and uncertainty into the model's output.

---


# Southern California Wildfire Threat Index — Meteo 473


## Team

| Group member | Role and specific contributions |
|---|---|
| Isabella Maser | [Data processing, validation, plotting...] |
| Eli Posa | [Index methodology, JS interaction...] |
| Claire Ross | [Index methodology, JS interaction...] |

## Purpose and audience

[Who should use this index? Which weather-related question does it answer?]

## Method

- **Model / dataset:** HRRR, 2025-01-09 18:00, Palisades Fires
- **Variables and units:** 	Air Quality	(ppm), Surface Wind Speed	(mph), Surface Wind Direction	(degrees), Precipitation (inches), Vertical Velocity (mph), Smoke (µg/m³)
- **Index function:** $$Severity = 0.5(Smoke) + 0.15(Wind) + 0.15(Wind Direction) + 0.1(Vertical Velocity) + 0.1(-Precipitation)$$
The inputs weighted the most is smoke mass density, as these observations have the most significant impact on human health. Next, wind would be weighted the most to show where smoke will the transported to predict where air quality will worsen over the time period. Wind is separated into two components, speed and direction. Higher wind speeds in a given direction will bring smoke more quickly into certain areas. Wind directions from certain areas will not impact the greater Los Angeles region. Vertical velocity and precipitation still contribute, but their impacts are smaller compared to AQI and wind, as they have low values for a majority of the region. All variables will be normalized on a 0-100 scale before being used in the severity calculation. This weighting is done by maintaining the fraction of the data on a min-max spread. This fraction is transformed to be out of 100, allowing for weighting to occur properly.
- **Scale interpretation:**
  
| Score Range | Air Quality Status | Public Health Impact |
| :--- | :--- | :--- |
| **Low (Near 0)** | Good / Unimpacted | Safe conditions for everyone, including sensitive groups. |
| **High (Near 100)** | Dangerous | Unsafe air quality conditions due to heavy wildfire smoke. |
- **Limitations:** Because the model relies on meteorological conditions, days with low precipitation, high vertical velocity, and strong winds blowing toward populated areas can trigger a high-risk alert even when minimal smoke is actually present. Additionally, the index assumes that higher wind speeds in specific directions will transport smoke into populated regions, which can create false alarms when strong winds instead disperse and clear smoke out of an area more quickly. Finally, missing meteorological or air quality observations on certain days must be filtered out before the index can be calculated and displayed, introducing potential gaps and uncertainty into the model's output.

---

## Results

[Describe one high-end and one low-end result with specific evidence. State whether images are historical or live.]

## How to reproduce

1. Set up [Python version and necessary environment, e.g. conda environment details].
2. Obtain [model, source, initialization, variables, access instructions] and save to `data/` locally. **Do not upload large GRIB/NetCDF data.**
3. Run [`python path/to/your_processing_script.py`] to create local data outputs.
4. Run [`python path/to/your_plot_script.py`] to create images for all forecast lead times.
5. Place images at `website/images/` (or [your chosen relative path]) and open `website/index.html` in a browser.

## Repository organization

| Path | Purpose |
|---|---|
| `website/` | HTML / CSS / JavaScript and final displayed PNGs |
| `scripts/` | Code for calculating the index and exporting plots |
| `notebooks/` | Explanatory and evaluation notebooks |
| `docs/` | Methods, evaluation, accessibility and disclosures |
| `data/` | Local model files only; ignored by GitHub |

## Collaboration and AI use

- See `AI_DISCLOSURE_AND_CONTRIBUTIONS.md` for individual responsibilities, examples of tests performed, and use of AI tools.
- Each member contributed through their own GitHub account using the repository web interface. [Link to visible contributions or commit history.]

## Site / code links

- Website: https://www.meteo.psu.edu/meteo473/fa26/group3/#about 
- GitHub repository: https://github.com/IsabellaMaser/Wildfire-Threat-Index

## License

[Choose an appropriate LICENSE and attribute any third-party code/images/data.]






