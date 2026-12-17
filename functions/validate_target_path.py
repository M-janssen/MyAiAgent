import os

def validate_target_path(working_directory: str, target: str) -> tuple[bool, str|None]:
    try:
        wdabspath = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(wdabspath, target))
        return os.path.commonpath([wdabspath, target_path]) == wdabspath, target_path
    except:
        raise RuntimeError("Error: something happened with the os library function within validate_target_path()")