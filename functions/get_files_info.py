import os

def validate_target_directory(working_directory: str, directory: str) -> tuple[bool, str|None]:
    try:
        wdabspath = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(wdabspath, directory))
        return os.path.commonpath([wdabspath, target_directory]) == wdabspath, target_directory
    except:
        raise RuntimeError("Error: something happened with the os library function within validate_target_directory()")


def get_files_info(working_directory: str, directory: str) -> str:
    try:
        valid_target_dir, target_directory = validate_target_directory(working_directory, directory)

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
