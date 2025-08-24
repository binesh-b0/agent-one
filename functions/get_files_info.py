import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    base_path = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_directory, directory))
    
    if not os.path.isdir(target_path):
        return f'Error: "{directory}" is not a directory'
    
    if not target_path.startswith(base_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    try:
        contents = os.listdir(target_path)
        result = f"Result for {'current' if directory == '.' else directory} directory:"
        for item in contents:
            full_item_path = os.path.join(target_path, item)
            size = os.path.getsize(full_item_path)
            is_directory = os.path.isdir(full_item_path)
            result += f"\n - {item}: file_size={size} bytes, is_dir={is_directory}"
        return result
    except Exception as error:
        return f'Error: {error}'
    
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)