import subprocess
import sys
import os
def run_streamlit_app():
    """Execute the Streamlit app in a new terminal window with virtual environment activation."""
    if sys.platform == 'win32':
        # Windows - chain commands with && and use call for activate
        cmd = 'start cmd /k "cd C:\\Users\\Saad && .\\venv\\Scripts\\activate && cd C:\\projetWazuh\\wazuh-docker\\single-node\\src && streamlit run app.py"'
        return subprocess.Popen(cmd, shell=True)

def run_script_in_terminal(script_path):
    """Execute a Python script in a new terminal window."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_script_path = os.path.join(script_dir, script_path)
    
    if not os.path.exists(full_script_path):
        print(f"Error: Script {full_script_path} not found")
        return None
    
    if sys.platform == 'win32':
        # Windows
        cmd = f'start cmd /k python "{full_script_path}"'
        return subprocess.Popen(cmd, shell=True)
if __name__ == "__main__":
    print("Launching streamer.py in a new terminal...")
    process1 = run_script_in_terminal("streamer.py")
    
    print("Launching ml_enricher.py in a new terminal...")
    process2 = run_script_in_terminal("ml_enricher.py")
    
    print("Both scripts launched in separate terminals")

    print("Launching Streamlit app in a new terminal...")
    process3 = run_streamlit_app()