import os
import sys
from dotenv import load_dotenv
from google.genai import types, Client
import argparse

from config import config
from call_function import call_function


load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')
if not api_key:
    raise RuntimeError('API key not found')


def main():
    # add parser
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument('user_propmpt', type=str, help='User prompt')
    parser.add_argument('--verbose', action='store_true', help='Enable verbose output')
    args = parser.parse_args()
    # add genai variables
    client = Client(api_key=api_key)
    model = 'gemini-2.5-flash'
    # get prompt
    prompt = args.user_propmpt
    # conduct a message with history
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    # agent loop
    for _ in range(20):
        # call api
        response = client.models.generate_content(
            model = model,
            contents = messages,
            config = config,
        )
        if response.candidates:
            for candid in response.candidates:
                messages.append(candid.content)
        # show results
        if response.usage_metadata:
            if args.verbose:
                print(f'User prompt: {prompt}')
                print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
                print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
                function_call_results = []
                if response.function_calls:
                    for function_call in response.function_calls:
                        # print(f"Calling function: {function_call.name}({function_call.args})")
                        function_call_result = call_function(function_call, True)
                        if not function_call_result.parts[0].function_response:
                            raise Exception('Error: No function call response item returned')
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                        function_call_results.append(function_call_result.parts[0])
                        messages.append(types.Content(role="user", parts=[function_call_result.parts[0]]))
                else:
                    print(f'Response:\n {response.text}')
                    sys.exit(0)
            else:
                function_call_results = []
                if response.function_calls:
                    for function_call in response.function_calls:
                        # print(f"Calling function: {function_call.name}({function_call.args})")
                        function_call_result = call_function(function_call)
                        if not function_call_result.parts[0].function_response:
                            raise Exception('Error: No function call response item returned')
                        function_call_results.append(function_call_result.parts[0])
                        messages.append(types.Content(role="user", parts=[function_call_result.parts[0]]))
                else:
                    print(f'Response:\n {response.text}')
                    sys.exit(0)
        else:
            raise RuntimeError('api call failed')
    print('Not able to solve the problem')
    sys.exit(1)
    

if __name__ == "__main__":
    main()