import os
from config import *
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wd_full_path = os.path.abspath(working_directory)
        target_full_path = os.path.normpath(os.path.join(wd_full_path, file_path))

        if os.path.commonpath([wd_full_path, target_full_path]) != wd_full_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        file = open(target_full_path)
        content = file.read(MAX_CHARACTERS)
        if file.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
        return content
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Gets file content of a specified file, up to a maximum of {MAX_CHARACTERS} characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)