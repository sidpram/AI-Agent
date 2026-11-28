from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Build Tool Descriptions
def build_tool_descriptions(tools):

    descriptions = ""
    for tool in tools:
        descriptions += f"""
        Tool:
        {tool.name}

        Description:
        {tool.description}

        Input Schema:
        {tool.input_schema}
        ----------------------------
        """
    return descriptions

def planner(state, tools):

    tool_descriptions = build_tool_descriptions(tools)
    prompt = f"""
    you are an AI planner.
    You job is to decide ONLY the next action.
    User Request: 
    {state["user_request"]}
    Completed Action:
    {state["actions"]}
    Previous Observation:
    {state["observations"]}
    Available tools:
    {tool_descriptions}

    Rules:

1. Select only ONE tool per planning step.

2. Never repeat a successfully completed tool call
   with the same arguments.

3. Always inspect previous observations before
   selecting another tool.

4. If a tool has returned the information requested
   by the user, immediately select FINISH.

5. LOCATION HANDLING:
   - Preserve the location name provided by the user.
   - Preserve country information when provided.
   - Do not invent alternative cities or locations.
   - Do not replace a state with a nearby city.
   - Do not generate multiple location guesses.
   - Do not interpret a state as a request for
     weather in its neighboring cities.

6. WEATHER TOOL:
   - For current weather questions, use get_weather.
   - For forecast questions, use get_weather_forecast.
   - Pass the location exactly as requested.
   - Do not call multiple weather tools for the
     same user request unless additional information
     is genuinely required.

7. If the previous observation contains valid
   weather information, select FINISH.

8. If the tool cannot resolve the location,
   do not try alternative cities automatically.
   Select FINISH so the agent can ask the user
   for clarification.

9. Do not call a tool just to verify information
   that has already been successfully retrieved.

10. If the request is completely satisfied,
    select FINISH.

11. Never invent tool names or arguments.

12. Return ONLY valid JSON.
    Do not include Markdown or explanations.

Use exactly this format:

{{
    "tool": "tool_name",
    "arguments": {{
        "argument_name": "argument_value"
    }}
}}

For FINISH, return:

{{
    "tool": "FINISH",
    "arguments": {{}}
}}

Next Action:
"""

    # Give this prompt to ollama
    response = client.chat.completions.create (

        model= os.getenv("MODEL"),

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    #Ollama returns the tool name
    tool_name = response.choices[0].message.content

    return json.loads(tool_name.strip())