import os

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))
        valid_target_dir = (
            os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
        )
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            f_content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                f_content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return f_content
    except (PermissionError, OSError) as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: An unexpected error occured {str(e)}"
