import requests

url = requests.get("https://api.open-meteo.com/v1/forecast?latitude=49.3134&longitude=15.7671&daily=temperature_2m_max,wind_speed_10m_max,precipitation_probability_max&past_days=1&forecast_days=3")

wind1 = url.daily.wind_speed_10m_max[1]

temp0 = url.daily.temperature_2m_max[0];
temp1 = url.daily.temperature_2m_max[1]

tempdiff = temp1-temp0

rain_y = url.daily.precipitation_probability_max[0]
rain0 = url.daily.precipitation_probability_max[1]
rain1 = url.daily.precipitation_probability_max[2]
rain2 = url.daily.precipitation_probability_max[3]

#

#

# Here is the resolving of the text options for wind
if wind1 > 35.0:
    windres = 3 #really windy

elif wind1 > 25.0:
    windres = 2 # windy
elif wind1 > 15.0:
    windres = 1 # slightly windy
else: windres = 0 # almost no wind?

# temperatures resolving
if tempdiff >= 5:
    tempres = 2
elif tempdiff > -5:
    tempres=1
else: tempres = 0

# rain resolving, im lazy asf i know
# 0 keep away umbrella, 1 put away umbrella, 2 keep umbrella, 3 take umbrella

if rain1 >= 50:
    if rain0>= 50: 
        rainres = 2
    else: rainres = 3
else: 
    if rain0>=50:
        rainres = 1
    else: rainres = 0

### different, more complicated version
#if rain0 >= 50:
#    if rain1 or rain2 >= 50:
#        rainres = 2
#    else: rainres = 1
#
#elif rain_y >= 50:
#    if rain1 >= 50:
#        rainres = 2
 #   else: rainres = 0
#
#else: 
#    if rain1 >= 50:
#        rainres = 3
#    else: rainres = 0 
###
