import os
from get_files_info import validate_target_directory
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path:str) -> str:
    is_valid_target, target_directory = validate_target_directory(working_directory, file_path)

    if not is_valid_target:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_directory):
        return f'Error: File not found or is not a regular file: "{target_directory}"'

    with open(target_directory, "r") as file:
        content = file.read(MAX_CHARS)
        if file.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    return content
