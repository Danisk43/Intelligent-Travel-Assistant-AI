import os
import requests
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv


load_dotenv()
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


@tool("get_weather", return_direct=True)
def get_weather(city: str) -> str:
    """
    Fetch current weather information for the given city using WeatherAPI.
    """
    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}"
    try:
        response = requests.get(url)
        data = response.json()
        if "error" in data:
            return f"Error: {data['error']['message']}"
        location = data["location"]["name"]
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        humidity = data["current"]["humidity"]
        return f"Weather in {location}: {condition}, {temp_c}°C, Humidity {humidity}%."
    except Exception as e:
        return f"Weather fetch failed: {e}"


search = DuckDuckGoSearchRun(name="search_top_attractions")

@tool("get_attractions", return_direct=True)
def get_attractions(city: str) -> str:
    """
    Search for top tourist attractions in a city using DuckDuckGo.
    """
    query = f"Top tourist attractions in {city}"
    return search.run(query)


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    google_api_key=GEMINI_API_KEY,
    temperature=0.4
)


prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI Travel Assistant. "
               "Given a user's city, fetch the current weather and list top attractions. "
               "Use your tools smartly and respond clearly."),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])


tools = [get_weather, get_attractions]
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)


def main():
    print("🌍 Welcome to the AI Travel Assistant!")
    city = input("Enter your destination city: ").strip()

    if not city:
        print("⚠️ Please enter a valid city name.")
        return

    user_input = f"Find the weather and top attractions in {city}."
    response = agent_executor.invoke({"input": user_input})

    print("\n🧾 Travel Assistant Report:")
    print(response["output"])


if __name__ == "__main__":
    main()
