import os
from .validate_target_path import validate_target_path

def get_files_info(working_directory: str, directory: str) -> str:
    try:
        valid_target_dir, target_directory = validate_target_path(working_directory, directory)

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'
        
        listitems_target_directory = os.listdir(target_directory)
        listiteminfo = {}
        for listitem in listitems_target_directory:
            listitempath = os.path.normpath(os.path.join(target_directory, listitem))
            iteminfo = {"file_size": os.path.getsize(listitempath), "is_dir": os.path.isdir(listitempath)}
            listiteminfo.update({listitem: iteminfo})
            
        success_string = ""

        for key, value in listiteminfo.items():
            success_string = '\n'.join([success_string, f"- {key}: file_size={value["file_size"]} bytes, is_dir={value["is_dir"]}"]).strip()

        return success_string
        
    except:
        raise RuntimeError("Error: something happened with the os library functions within get_files_info()")

if __name__ == "__main__":
    get_files_info(".", "calculator")
