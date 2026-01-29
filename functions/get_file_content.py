import os
from config import MAX_CHARS

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file specified relative to the working directory, providing content up to 10,000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):

    try:
        abs_working_dir = os.path.abspath(working_directory)

        target_file_path = os.path.join(abs_working_dir, file_path)

        valid_file_path = os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir

        if not valid_file_path:
            return f'Error: cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string

    except Exception as e:
        return f'Error: when trying to read {file_path}: {e}'