import os
from google.genai import types

from constants import MAX_CHAR_READ


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
        print(target_file_abs)
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        content = ''
        with open(target_file_abs, 'r') as file:
            content += file.read(MAX_CHAR_READ)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHAR_READ} characters]'
        return content
    except Exception as e:
        return f'Error: {e}'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads a file content in a specified directory relative to the working directory, providing the first {MAX_CHAR_READ} characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to read file from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)