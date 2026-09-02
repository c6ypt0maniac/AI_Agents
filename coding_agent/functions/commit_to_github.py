import os
import subprocess
from google.genai import types
def commit_to_github(working_directory: str, file_path: str, message: str, remote: str = "origin", branch: str = "main"):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    final_string = ""
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error"{file_path}" is not in the working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        
        output = subprocess.run(["git", "remote", "-v"], cwd = abs_working_dir, timeout=30, capture_output = True, text=True)
        if output.returncode != 0:
            return f"git remote -v failed (code {output.returncode})\nSTDOUT: {output.stdout}\nSTDERR: {output.stderr}"

        output = subprocess.run(["git", "add", abs_file_path], cwd = abs_working_dir, timeout=30, capture_output = True, text=True)
        if output.returncode != 0:
            return f"git add failed (code {output.returncode})\nSTDOUT: {output.stdout}\nSTDERR: {output.stderr}"

        output = subprocess.run(["git", "commit", "-m", message], cwd = abs_working_dir, timeout=30, capture_output = True, text=True)
        if output.returncode != 0 and "nothing to commit" not in output.stdout:
            return f"git commit failed (code {output.returncode})\nSTDOUT: {output.stdout}\nSTDERR: {output.stderr}"
       
        output = subprocess.run(["git", "pull", "--rebase", remote, branch], cwd=abs_working_dir, timeout=30, capture_output=True, text=True)
        if output.returncode != 0:
            return f"git pull --rebase failed (code {output.returncode})\nSTDOUT: {output.stdout}\nSTDERR: {output.stderr}"
        
        output = subprocess.run(["git", "push", remote, branch], cwd = abs_working_dir, timeout=30, capture_output = True, text=True)
        if output.returncode != 0:
            return f"git push failed (code {output.returncode})\nSTDOUT: {output.stdout}\nSTDERR: {output.stderr}"

        final_string += f"""
        STDERR: {output.stderr}
        """
        
        return final_string
    except Exception as e:
        return f'Error: executing Git pipeline: {e}'
    
schema_commit_to_github = types.FunctionDeclaration(
    name="commit_to_github",
    description="Stages, commits, and pushes a specific modified Python file to a remote GitHub repository branch.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the current directory.",
            ),
            "message": types.Schema(
                type=types.Type.STRING,
                description="A required string describing the changes being saved in this commit",
            ),
            "remote": types.Schema(
                type=types.Type.STRING,
                description="An optional string specifying the remote repository nickname, defaulting to 'origin'.",
            ),
            "branch": types.Schema(
                type=types.Type.STRING,
                description="An optional string specifying the target development branch name, defaulting to 'main'",
            ),
        },
        required=["file_path", "message"]
    ),
)