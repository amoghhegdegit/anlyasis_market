import subprocess
import time
import webbrowser
import os
import sys

def main():
    print("Starting AI Stock Platform (Local Mode)...")
    
    # Start Backend
    print("Launching Backend API...")
    backend = subprocess.Popen([sys.executable, "-m", "uvicorn", "api:app", "--host", "127.0.0.1", "--port", "8000"], cwd=os.getcwd())
    
    # Start Frontend (Assuming user has npm installed; for a compiled binary we would serve static files from FastAPI)
    # For dev experience, we launch next dev. For prod, we would build and serve.
    # To keep it simple and consistent with current setup:
    print("Launching Frontend UI...")
    frontend_cwd = os.path.join(os.getcwd(), "web")
    frontend = subprocess.Popen(["npm.cmd", "run", "dev"], cwd=frontend_cwd, shell=True)

    print("Waiting for services to initialize...")
    time.sleep(5)
    
    url = "http://localhost:3000"
    print(f"Opening {url} in browser...")
    webbrowser.open(url)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        backend.terminate()
        # frontend is a shell process, might need harder kill on windows but usually fine for dev
        frontend.terminate()
        sys.exit(0)

if __name__ == "__main__":
    main()
