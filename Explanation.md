Travel Assistant AI

i. How the Smart Agent Thinks (LLM Reasoning)

The Gemini AI acts like a smart helper that can think and use tools.

Step 1: It understands what you ask When you type a city name, the AI
figures out that it needs to find both the weather and the top
attractions.

Step 2: It uses tools The AI calls two tools: - one for weather
(WeatherAPI) - one for attractions (DuckDuckGo search)

Step 3: It makes a final answer After getting the data, it combines both
into one clear reply.



ii. How the Program Works

Simple Flow

    1. You type a city → "Paris"
    2. The AI calls get_weather(city)
    3. The AI calls get_attractions(city)
    4. Both results come back
    5. The AI writes a short report with weather and attractions

The 3 Main Parts

Part 1: Get Weather (get_weather) - Fetches live weather from
WeatherAPI.com - Shows temperature, humidity, and condition

Part 2: Get Attractions (get_attractions) - Uses DuckDuckGo to find top
tourist spots - Returns a list of attractions

Part 3: Combine Results (Gemini LLM) - Reads both results - Writes a
clean answer for the user



What the Code Does

The main file runs this process:

``` python
def main():
    city = input("Enter city:")
    user_input = f"Find the weather and top attractions in {city}."
    response = agent_executor.invoke({"input": user_input})
    print(response["output"])
```

Summary

Think → Use Tools → Combine → Reply → Done!

1.  AI understands what you want
2.  Calls tools to get real info
3.  Combines and writes a friendly answer
4.  Shows the report in the terminal
