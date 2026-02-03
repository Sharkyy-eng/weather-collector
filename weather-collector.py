import time, cyberpi
from cyberpi import *

# Dictionary of Canadian Cities and their OpenWeather IDs
# You can expand this list by finding IDs at openweathermap.org
cities = {
    "toronto": "6167865",
    "vancouver": "6323121",
    "montreal": "6077243",
    "ottawa": "6094817",
    "calgary": "5913490",
    "halifax": "6324349",
    "london": "6058560" # London, Ontario
}

def fetch_and_display(city_name):
    city_id = cities.get(city_name.lower())
    if not city_id:
        cyberpi.console.println(f"City '{city_name}' not in list.")
        return

    cyberpi.led.show('purple purple purple purple purple')
    cyberpi.console.clear()
    cyberpi.console.println(f"Fetching {city_name}...")

    # Fetching dynamic cloud data
    humidity = cyberpi.cloud.weather('humidity', city_id)
    weather_desc = cyberpi.cloud.weather('weather', city_id)
    hi_temp = cyberpi.cloud.weather('max_temp', city_id)
    lo_temp = cyberpi.cloud.weather('min_temp', city_id)

    # UI Feedback
    cyberpi.led.on(45, 208, 0, "all")
    cyberpi.console.clear()
    cyberpi.console.println(f"{city_name.capitalize()}:")
    cyberpi.console.println(f"Sky: {weather_desc}")
    cyberpi.console.println(f"High: {hi_temp}°C")
    cyberpi.console.println(f"Low: {lo_temp}°C")
    cyberpi.console.println(f"Humidity: {humidity}%")
    
    # Audio response
    cyberpi.audio.play_until('prompt-tone')

@event.start
def on_start():
    cyberpi.console.println("Wi-Fi Connecting...")
    cyberpi.wifi.connect("Sharky", "dolby#0319")
    while not cyberpi.wifi.is_connect():
        cyberpi.led.on(141, 2, 255, "all")
        time.sleep(0.2)
        cyberpi.led.on(0, 0, 0, "all")
        time.sleep(0.2)
    cyberpi.audio.play_until('right')
    cyberpi.console.println("Ready! Press A to speak.")

@event.is_press('a')
def start_voice_recognition():
    cyberpi.led.on(0, 0, 255, "all") # Blue for listening
    cyberpi.console.println("Listening for city...")
    
    # Trigger cloud speech recognition
    # Parameters: (Server, Language, Recording time in seconds)
    cyberpi.cloud.speech_to_text.start("Microsoft", "English", 3)
    
    # Check for errors or results
    result = cyberpi.cloud.speech_to_text.get_result()
    
    if result:
        # Check if the spoken word matches a city in our dictionary
        matched_city = None
        for city in cities.keys():
            if city in result.lower():
                matched_city = city
                break
        
        if matched_city:
            fetch_and_display(matched_city)
        else:
            cyberpi.console.println(f"Heard: {result}")
            cyberpi.console.println("Try: Toronto, Halifax...")
    else:
        cyberpi.console.println("No speech detected.")
