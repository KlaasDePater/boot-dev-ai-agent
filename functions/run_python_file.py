import os
import subprocess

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