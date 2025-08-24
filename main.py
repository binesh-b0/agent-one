import os
import sys
from google import genai
from dotenv import load_dotenv
from google.genai import types
from prompt import system_prompt
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.write_file import write_file, schema_write_file
from functions.run_python_file import run_python_file, schema_run_python_file

functions = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file
}
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ]
)
def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    func = functions.get(function_call_part.name)
    if func and func in functions.values():
        result = func(working_directory=os.path.join(os.getcwd(), "./calculator"), **function_call_part.args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func.__name__,
                    response={"result": result},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func.__name__ if func else "unknown",
                    response={"error": f"Unknown function: {func}"},
                )
            ],
        )

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    verbose = True if "--verbose" in sys.argv else False
    min_args = 3 if verbose else 2
    if len(sys.argv) < min_args:
        print(f"Usage: python {sys.argv[0]} '<your prompt here>' [--verbose]")
        sys.exit(1)
    user_prompt = sys.argv[1]


    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    for _ in range(20):
        response,messages = generate_content(client, verbose,  messages)
        for candidate in response.candidates:
            # print(f"--- Candidate\n {candidate} ---")
            messages.append(candidate.content)
        
        if response.text:
            print(response.text)
            if verbose:
                print("---")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            break
        

def generate_content(client, verbose, messages):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            # logprobs=5,
        ),
    )
    
    function_call_part = response.function_calls[0] if response.function_calls else None
    if function_call_part:
        function_call_result = call_function(function_call_part, verbose)
        if not function_call_result.parts[0].function_response.response:
            raise ValueError("No response from function call")
        else:
            messages.append(types.Content(parts=function_call_result.parts, role="user"))
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    return response,messages

if __name__ == "__main__":
    main()
