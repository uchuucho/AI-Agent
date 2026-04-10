import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    # Configuration and environment setup
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        # Raising error if environment is not configured
        raise RuntimeError("Environment variable not found!")
    # CLI definition
    parser = argparse.ArgumentParser(description="Chatbot")
    # The prompt sent to the model
    parser.add_argument("user_prompt", type=str, help="User prompt")
    # A toggle to show technical data (token and prompt)
    # "store_true" -> argument will be parsed as bool, true if flag is set
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Initializing thee AI client and preparing content
    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    completed = False

    for _ in range(20):
        # API request
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # Output handling
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        function_results_parts = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)

                if not function_call_result.parts:
                    raise RuntimeError(
                        f"Function call {function_call.name} returned no parts."
                    )

                first_part = function_call_result.parts[0]
                if first_part.function_response is None:
                    raise RuntimeError(
                        f"Function call {function_call.name} missing function_response."
                    )

                if first_part.function_response.response is None:
                    raise RuntimeError(
                        f"Function call {function_call.name} has a None response field."
                    )

                function_results_parts.append(first_part)

                if args.verbose:
                    print(f" -> {first_part.function_response.response}")
            messages.append(types.Content(role="user", parts=function_results_parts))
        else:
            print(response.text)
            completed = True
            break
    if not completed:
        print(
            "\nError: The model reached the maximum number of iterations without final answer."
        )
        exit(1)


if __name__ == "__main__":
    main()
