import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes the content input to the specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="the content that will be written to the file."
            )
        },
        required=["file_path", "content"]
    ),
)

def write_file(working_directory, file_path, content):

    try:
        abs_working_dir = os.path.abspath(working_directory)

        target_file_path = os.path.join(abs_working_dir, file_path)
        # print(f"Target file path: {target_file_path}")

        valid_file_path = os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir

        if not valid_file_path:
            return f'Error: cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, 'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'
