import os
import argparse
from prompts import *
from config import *
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_functions import available_functions
from functions.call_function import call_function

def main():
    print(f"Hello from ai-agent {model_name}!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Could not load api key!")

    client = genai.Client(api_key=api_key)

    for _ in range(MAX_ITERATIONS):
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )
        if response.usage_metadata == None:
            raise RuntimeError("API response did not contain the expected metadata!")
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls != None:
            function_results = []
            for function_call in response.function_calls:
                result = call_function(function_call)
                if len(result.parts) == 0:
                    raise Exception(f"Result of function call {function_call.name} has an empty parts list!")
                if result.parts[0].function_response == None:
                    raise Exception(f"Result of function call {function_call.name} function_response is None!")
                if result.parts[0].function_response.response == None:
                    raise Exception(f"Result of function call {function_call.name} has a function_response, but the response is None!")
                function_results.append(result.parts[0])
                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            break
        if _ == MAX_ITERATIONS - 1:
            print(f"The model has not returned produced a final answer before reaching the maximum number of iterations {MAX_ITERATIONS}")
            exit(1)

if __name__ == "__main__":
    main()