import requests

# 🔑 Replace with your own API key
API_KEY = "e91365d0d0ed32f48ade764d4b57d0d3"

def get_weather(city):
    # Using HTTPS (important)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        # ✅ If request successful
        if response.status_code == 200:
            print(f"\n🌍 Weather in {city.capitalize()}:")
            print(f"🌡 Temperature: {data['main']['temp']}°C")
            print(f"💧 Humidity: {data['main']['humidity']}%")
            print(f"🌥 Condition: {data['weather'][0]['description']}")

        # ❌ If error occurs
        else:
            print(f"\n❌ Error: {data.get('message', 'Something went wrong')}")

    except requests.exceptions.RequestException:
        print("\n❌ Error: Unable to connect to the weather service")

# 🔁 Main loop
def main():
    print("=== Weather App ===")
    print("Type 'exit' to quit")

    while True:
        city = input("\nEnter city name: ")

        if city.lower() == 'exit':
            print("👋 Exiting program...")
            break

        if city.strip() == "":
            print("❌ Please enter a valid city name")
            continue

        get_weather(city)

# ▶ Run program
if __name__ == "__main__":
    main()