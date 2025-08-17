import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))    

    try:
        if not full_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File "{file_path}" not found.'
        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed_process= subprocess.run(["python", full_path, *args], capture_output=True, cwd = abs_working_dir, timeout=30, text=True)
        
        output = "" 
        if completed_process.stdout:
            output += "STDOUT:\n" + completed_process.stdout
        if completed_process.stderr:
            output += "\nSTDERR:\n" + completed_process.stderr

        if completed_process.returncode != 0:
            output += f"\nProcess exited with code {completed_process.returncode}"

        if not output.strip():
            return "No output produced."

        return output.strip()
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to execute, within the working directory.",\
                
                    ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING, 
                    description="Optional arguments passed to the Python file"
                ),
                description="The optional arguments to pass to the Python file being executed",\
                
                    ),
                },
            required = ["file_path",
        ],
    ),
)    