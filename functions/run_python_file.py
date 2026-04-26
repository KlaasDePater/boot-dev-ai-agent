import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd_full_path = os.path.abspath(working_directory)
        target_full_path = os.path.normpath(os.path.join(wd_full_path, file_path))

        if os.path.commonpath([wd_full_path, target_full_path]) != wd_full_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_full_path]
        if args:
            command.extend(args)
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = ""
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            output += "No output produced"
        else:
            output += f"STDOUT: {result.stdout}"
            output += f"STDERR: {result.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified Python file with specified arguments. Returns message if exit code is non-zero, and stdin or stderr if produced, and a message if neither stdin nor stderr was produced.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the Python file relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Array of arguments to be passed with the filepath. Default is None.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to be passed with the filepath."
                ),
            ),
        },
        required=["file_path"],
    ),
)