import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file_abs]
        if args:
            command.extend(args)
        process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        output = ''
        if process.returncode != 0: 
            output += f"Process exited with code {process.returncode}"
        if not process.stdout and not process.stderr:
            output += "No output produced"
        else:
            if process.stdout:
                output += f"STDOUT: {process.stdout}"
            if process.stderr:
                output += f"STDERR: {process.stderr}"
        return output
    except Exception as e:
        f"Error: executing Python file: {e}"