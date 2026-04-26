import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    files_info = []
    try:
        wd_full_path = os.path.abspath(working_directory)
        target_full_path = os.path.normpath(os.path.join(wd_full_path, directory))

        if os.path.commonpath([wd_full_path, target_full_path]) != wd_full_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_full_path):
            return f'Error: "{directory}" is not a directory'
        
        items = os.listdir(target_full_path)
        for item in items:
            item_path = os.path.join(target_full_path, item)
            files_info.append(f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}")
        return "\n".join(files_info)
    except Exception as e:
        return f"Error: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)