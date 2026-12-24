import requests


#############
# Weather forecast system
#############
url = requests.get("https://api.open-meteo.com/v1/forecast?latitude=49.2149&longitude=15.8817&daily=temperature_2m_max,precipitation_probability_max,wind_speed_10m_max&past_days=1&forecast_days=3")
url.raise_for_status()
data = url.json()

wind1 = data["daily"]["wind_speed_10m_max"][1]

temp0 = data["daily"]["temperature_2m_max"][0];
temp1 = data["daily"]["temperature_2m_max"][1]

tempdiff = temp1-temp0

rain1 = data["daily"]["precipitation_probability_max"][2]


msgwind = ["Close to no wind. " , "A little breezy. " , "Windy. ", "Very Windy."]
msgtemp = ["Colder tommorrow. ", "Approximately same temps tommorow. " , "Hotter tommorow. "]
msgrain = ["No need for an umbrella." , "Take the umbrella."]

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
# 2 warmer tommorow, 1 same temp, 0 colder tommorow
if tempdiff >= 5:
    tempres = 2
elif tempdiff > -5:
    tempres=1
else: tempres = 0

# rain resolving, im lazy asf i know
# 0 keep away umbrella, 1 put away umbrella, 2 keep umbrella, 3 take umbrella

if rain1 >= 50:
    rainres = 1
else: 
    rainres = 0

fullmsg = msgtemp[tempres] + msgwind[windres] + msgrain[rainres]

requests.post(f"https://ntfy.sh/woppawthr_42a17bc06", data=fullmsg.encode("utf-8"))

#Note: test successful. still have to work on integration with the raspberry pi zero 2, also i have to make a way to execute it at a set time.

###

###

#############
# --
#############