import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try: 
        wd_full_path = os.path.abspath(working_directory)
        target_full_path = os.path.normpath(os.path.join(wd_full_path, file_path))

        if os.path.commonpath([wd_full_path, target_full_path]) != wd_full_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_full_path), exist_ok=True)
        overwritten = open(target_full_path, mode='w').write(content)
        return f'Successfully wrote to "{file_path}" ({overwritten} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the contents of a specified file relative to the working directory with a specified content. Returns a message when successful with the number of characters overwritten.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)