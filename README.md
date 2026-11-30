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






