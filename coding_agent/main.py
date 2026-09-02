import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.write_file import write_file, schema_write_file
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.commit_to_github import commit_to_github, schema_commit_to_github

from call_function import call_function
def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    
    system_prompt = system_prompt = """You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
- List files and directories
- Read the content of a file
- Write to a file (create or update)
- Run a Python file with optional arguments
-Commit to Github after making changes

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
Do not use the current directory as an argument.

IMPORTANT: When asked about any file, ALWAYS call get_files_info first to 
discover the project structure. If the file isn't at the top level, call 
get_files_info on subdirectories until you locate it. Never assume a file path. ALWAYS test function and then ask to commit to to github at the end.

When asked to fix errors in a file:
1. Call get_files_info to locate the file
2. Call get_file_content to read it
3. Identify the bugs
4. Call write_file to write the corrected version
5. Run tests.py (not main.py) to verify the fix works
6. Ask the user if they want to commit, and get the branch and remote to use, then commit to Github
"""
    

    verbose_flag = "--verbose" in sys.argv
    
    messages = []
    while True:
        prompt = input()
        if(prompt.lower() in ("exit", "quit", "end")):
            break

        messages.append(types.Content(role="user", parts=[types.Part(text=prompt)]))

        

        
        available_functions = types.Tool(
            function_declarations=[schema_get_files_info,
                                schema_get_file_content,
                                schema_write_file,
                                schema_run_python_file,
                                schema_commit_to_github,
                                ],)

        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)


        max_iters = 30
        for i in range(max_iters):

            response = client.models.generate_content (
                model="gemini-2.5-flash",
                contents=messages,
                config=config,


            )
            
            if response is None or response.usage_metadata is None:
                print("response if malformed")

            if verbose_flag:
                print(f"User prompt: {prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            if response.candidates:
                for candidate in response.candidates:
                    if candidate is None or candidate.content is None:
                        continue
            
                    messages.append(candidate.content)
            
            if response.function_calls:
                for function_call_part in response.function_calls:
                    result = call_function(function_call_part, verbose_flag)
                    messages.append(result)
            else:
                print(response.text)
                break

        

main()