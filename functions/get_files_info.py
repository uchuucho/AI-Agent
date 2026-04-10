import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    """
    Lists metadata for items in a directory within the working directory
    Returns a formatted string of items in the directory or an error message.
    """
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        valid_target_dir = (
            os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        res_string = []
        items = os.listdir(target_dir)
        for item in items:
            full_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)

            line = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            res_string.append(line)

        return "\n".join(res_string)
    except (PermissionError, OSError) as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: An unexpected error occured {str(e)}"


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
        required=["directory"],
    ),
)
