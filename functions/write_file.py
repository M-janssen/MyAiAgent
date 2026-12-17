import os
from .validate_target_path import validate_target_path

def write_file(working_directory: str, file_path: str, content: str) -> str:
    file_path_is_valid, target_path = validate_target_path(working_directory, file_path)
    targetdirname = os.path.dirname(target_path)
    
    if not file_path_is_valid:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    elif os.path.isdir(targetdirname):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    if not os.path.exists(os.path.dirname(target_path)):
        try:
            os.makedirs(os.path.dirname(target_path), exist_ok=True)
        except:
            return f'Error: Could not make parent directories with os.makedirs({target_path}, exist_ok=True)'

    try:
        with open(target_path, "w") as file:
            file.write(content)
    except:
        return f'Error: Could not write content to file.'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

if __name__ == "__main__":
    write_file("calculator", "test/lorem2.txt", "omg please work I am so tired")