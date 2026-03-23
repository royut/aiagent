from call_function import available_functions
from prompts import system_prompt
from google.genai import types


# prompt config
config = types.GenerateContentConfig(
    tools=[available_functions],
    system_instruction=system_prompt
)