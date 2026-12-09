# Southern California Wildfire Threat Index — Meteo 473


## Team

| Group member | Role and specific contributions |
|---|---|
| Isabella Maser | Created Github repository, Wrote ReadMe, Uploaded files to Github, Wrote Methods and Interpritation, created 'Variable Explorer' page|
| Eli Posa | Figured out which license to use for the project & created the LICENSE.md file, wrote the About section on the website |
| Claire Ross | Created Methods and About Us pages and modified website theme within styles.css and script.js. Linked pages across all html files within the website. |

## Purpose and audience
The target users for our threat index are citizens in Southern California. Our model aims to predict severe air quality events from wildfire smoke in metropolitan areas of Southern California, allowing citizens to understand health risks even if they are not directly impacted by fires themselves.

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
**High-End Case:** The January 9, 2025 HRRR forecast, initialized at 02 UTC and valid at 22 UTC (+20 hours), produced an MS2 threat index ranging from 12.33 to 83.58.

**Low-End Case:** The January 7, 2025 HRRR forecast, initialized at 00 UTC and valid at 06 UTC (+6 hours), produced an MS2 threat index ranging from 8.70 to 84.47.

Both cases represent historical HRRR model forecasts from January 2025. 

---
## How to reproduce

1. Set up JupyterLab.
2. Obtain the HRRR sfc product via AWS initialized 2025-01-09 18:00. Include variables surface wind speed, surface wind direction, precipitation, and vertical velocity and save to `data/` locally. See 'MS1.ipynb" cell 16. 
3. Run `threat_index.py` to create images for all forecast lead times. See MS2.ipynb
4. Place images at `website/images/`

## Repository organization

| Path | Purpose |
|---|---|
| `README.md` | Purpose/audience, model/input variables, formula, execution instructions, limitations, team |
| `LICENSE` | Explains permitted reuse of original code |
| `AI_DISCLOSURE_AND_CONTRIBUTIONS` | Each individuals contributions to the project and how AI was used |
| `MS1.ipynb` | Project notebook for milestone one |
| `MS2.ipynb` | Project notebook for milestone two|
| `threat_index.py` | Code for our threat index|

## Collaboration and AI use

- See [`AI_DISCLOSURE_AND_CONTRIBUTIONS.md`](https://github.com/IsabellaMaser/Wildfire-Threat-Index/blob/main/AI_DISCLOSURE_AND_CONTRIBUTIONS.md) for individual responsibilities, examples of tests performed, and use of AI tools.
- Each member contributed through their own GitHub account using the repository web interface. (https://github.com/IsabellaMaser/Wildfire-Threat-Index/commits)

## Site / code links

- Website: https://www.meteo.psu.edu/meteo473/fa26/group3/#about 
- GitHub repository: https://github.com/IsabellaMaser/Wildfire-Threat-Index

## License
[LICENSE.md ](https://github.com/IsabellaMaser/Wildfire-Threat-Index/blob/main/LICENSE.md)






