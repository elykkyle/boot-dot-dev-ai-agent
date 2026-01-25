import os

def get_files_info(working_directory, directory="."):

    try:

        working_dir_abs = os.path.abspath(path=working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory.'

        items = list(os.listdir(target_dir))
        results = []

        for item in items:
            item_abs = os.path.join(target_dir, item)
            # print(item, os.path.getsize(item_abs))
            results.append(f"- {item}: file_size={os.path.getsize(item_abs)} bytes, is_dir={os.path.isdir(item_abs)}")


        formatted_results = "\n".join(results)
        return formatted_results

    except Exception as e:

        return f"Error listing files: {e}"