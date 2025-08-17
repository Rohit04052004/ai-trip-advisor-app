from crewai import Agent, Task, Crew, Process
from langchain_community.chat_models.ollama import ChatOllama
from crewai_tools import WebsiteSearchTool, ScrapeWebsiteTool
from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults

# Web search tool using DuckDuckGo
@tool
def search_web_tool(query: str):
    """
    Searches the web and returns results.
    """
    search_tool = DuckDuckGoSearchResults(num_results=10, verbose=True)
    return search_tool.run(query)



# Centralized LLM Configuration
llm = ChatOllama(model="ollama/llama3", base_url="http://localhost:11434")

# Agents
guide_expert = Agent(
    role="City Local Guide Expert",
    goal="Provides information on things to do in the city based on user interests.",
    backstory="A local expert passionate about sharing city experiences.",
    tools=[search_web_tool],
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

location_expert = Agent(
    role="Travel Trip Expert",
    goal="Provides travel logistics and essential information.",
    backstory="A seasoned traveler who knows everything about different cities.",
    tools=[search_web_tool],  
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

planner_expert = Agent(
    role="Travel Planning Expert",
    goal="Compiles all gathered information to create a travel plan.",
    backstory="An expert in planning seamless travel itineraries.",
    tools=[search_web_tool],
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

# Tasks
def location_task(agent, origin, destination, start_date, end_date):
    return Task(
        description=f'Find travel logistics from {origin} to {destination} between {start_date} and {end_date}.',
        agent=agent,
        expected_output='A summary of travel options, including flights, trains, and buses.'
    )

def guide_task(agent, destination, interests, start_date, end_date):
    return Task(
        description=f'Find things to do in {destination} based on {interests} between {start_date} and {end_date}.',
        agent=agent,
        expected_output='A list of recommended activities and attractions.'
    )

def planner_task(context, agent, destination, interests, start_date, end_date):
    return Task(
        description=f'Create a travel plan for a trip to {destination} based on {interests} between {start_date} and {end_date}.',
        agent=agent,
        context=context,
        expected_output='A detailed travel itinerary.'
    )