# Wildfire Threat Index

Our index looks at the air quality across Southern California. We are looking specifically at the Palisades Fires that started January 8th 2025 at 00z and burned until January 31st 2025 at 00z. The target users for our threat index are citizens in Southern California. Our model aims to predict severe air quality events from wildfire smoke in metropolitan areas of Southern California, allowing citizens to understand health risks even if they are not directly impacted by fires themselves. Our scale is from 0-100 with 100 indicating dangerous air quality conditions from smoke and 0 representing unimpacted areas. Wildfires and smoke have harmful effects on health due to the fine particulate matter, hazardous gases, and chemicals found within smoke. This can cause respiratory issues, cardiovascular stress, and fatigue, along with long term effects such as lung disease or cancer.

Our input variables are air quality	(ppm), surface wind speed	(mph), surface wind direction (degrees), precipitation (inches), vertical velocity (mph), and smoke (µg/m³). Wind speed, direction and precipitation impact the effect of wildfires and smoke on air quality. Depending on the direction and speed of the wind blowing the smoke, some areas may have a better air quality than others. Precipitation also impacts air quality as drier air tends to lead to worse air quality as it takes longer for the hazardous particles to reach the ground. This results in areas experiencing poor air qualities for longer amounts of time. The formula we used to calculate the severity of the wildfire impacts is 

$$Severity = 0.5(Smoke) + 0.15(Wind) + 0.15(Wind Direction) + 0.1(Vertical Velocity) + 0.1(-Precipitation)$$

The input weighted the most is smoke mass density, as these observations have the most significant impact on human health. Next, wind would be weighted highly to show where smoke will the transported to predict where air quality will worsen over the time period. Wind is separated into two components, speed and direction. Higher wind speeds in a given direction will bring smoke more quickly into certain areas. Wind directions from certain areas will not impact the greater Los Angeles region. Vertical velocity and precipitation still contribute, but their impacts are smaller compared to smoke density and wind, as they have low values for a majority of the region. All variables will be normalized on a 0-100 scale before being used in the severity calculation. This weighting is done by maintaining the fraction of the data on a min-max spread. This fraction is transformed to be out of 100, allowing for weighting to occur properly.

This index carries several limitations and uncertainties that can lead to false alarms or data gaps. Because the model relies on meteorological conditions, days with low precipitation, high vertical velocity, and strong winds blowing toward populated areas can trigger a high-risk alert even when minimal smoke is actually present. Additionally, the index assumes that higher wind speeds in specific directions will transport smoke into populated regions, which can create false alarms when strong winds instead disperse and clear smoke out of an area more quickly. Finally, missing meteorological or air quality observations on certain days must be filtered out before the index can be calculated and displayed, introducing potential gaps and uncertainty into the model's output.







