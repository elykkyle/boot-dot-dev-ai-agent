import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function



def main():

    model_name = "gemini-2.5-flash"

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="An AI Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    # print(messages)

    for _ in range(20):
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                tools = [available_functions],
                system_instruction=system_prompt,
                )
            )

        if response.usage_metadata == None:
            raise RuntimeError("No usage metadata. Failed API request?")

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)



        prompt_token_count = response.usage_metadata.prompt_token_count
        candidates_token_count = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {candidates_token_count}")

        function_calls = response.function_calls

        # messages.append(types.Content(role="user", parts=function_calls))

        function_responses = []

        if function_calls != None:
            for function_call in function_calls:
                function_name = function_call.name
                function_args = function_call.args
                print(f"Function call: {function_call}")
                print(f"Calling function: {function_name}({function_args})")
                function_call_result = call_function(function_call)
                print(f"FUNCTION CALL RESULT: {function_call_result}")
                if len(function_call_result.parts) == 0:
                    raise Exception("empty function call result parts")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("None function_response")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("None function_response.response")
                function_responses.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(f"The end: {response.text}")
            break

        messages.append(types.Content(role="user", parts=function_responses))


if __name__ == "__main__":
    main()
