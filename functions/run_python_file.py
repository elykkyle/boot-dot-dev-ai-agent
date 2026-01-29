import os, subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="executes the specified file using python",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="an array of the arguments passed in to the command to execute the file.",
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)

        target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # print(f"Target file path: {target_file_path}")

        valid_file_path = os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir

        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]

        if args:
            command.extend(args)

        completed_process = subprocess.run(command, text=True, timeout=30, capture_output=True)

        output = ""
        return_code = completed_process.returncode
        if return_code != 0:
            output += f"Process exited with return code {return_code}"
        stdout = completed_process.stdout
        if stdout:
            if len(output) > 0:
                output += " "
            output += f"STDOUT: {stdout}"
        stderr = completed_process.stderr
        if stderr:
            if len(output) > 0:
                output += " "
            output += f"STDERR: {stderr}"

        if not stdout and not stderr:
            output += "No output produced"

        return output


    except Exception as e:
        return f"Error: {e}"
