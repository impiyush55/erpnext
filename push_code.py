import os
import subprocess
import shutil

repo_url = "https://github.com/impiyush55/erpnext.git"
temp_repo_dir = "erpnext_temp_repo"

def run_cmd(cmd):
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        # Ignore pull errors initially as it might be an empty remote or no history issue
        if "git pull" not in cmd and "git commit" not in cmd:
            print(f"Error executing: {cmd}")
            print(result.stderr)
        return False
    return True

def main():
    try:
        # Check if git is available
        if not run_cmd("git --version"):
            print("Git is not found. Please run this script in Git Bash.")
            return

        # Ensure we are in the main project directory
        project_dir = r"d:\Projects\erpnext\erpnext-develop"
        os.chdir(project_dir)
        print(f"Working in: {os.getcwd()}")

        # Clean up the temporary repo we used earlier so it doesn't get committed inside this repo
        if os.path.exists(temp_repo_dir):
            print(f"Cleaning up temporary folder: {temp_repo_dir}")
            def handle_remove_readonly(func, path, exc):
                import stat
                os.chmod(path, stat.S_IWRITE)
                func(path)
            shutil.rmtree(temp_repo_dir, onerror=handle_remove_readonly)

        # Initialize git if not already present
        if not os.path.exists(".git"):
            print("Initializing Git repository...")
            run_cmd("git init")

        # Setup remote origin
        res = subprocess.run("git remote -v", shell=True, capture_output=True, text=True)
        if "origin" not in res.stdout:
            run_cmd(f"git remote add origin {repo_url}")
        else:
            run_cmd(f"git remote set-url origin {repo_url}")

        # Checkout main branch
        run_cmd("git checkout -b main || git checkout main")

        print("\nPulling the latest documentation changes you just merged from GitHub...")
        # We allow unrelated histories because the GitHub repo history and local might differ
        run_cmd("git pull origin main --rebase=false --allow-unrelated-histories")

        print("\nAdding all application code files to Git (this might take a minute)...")
        run_cmd("git add .")

        print("Committing the source code...")
        run_cmd('git commit -m "feat: add ERPNext application source code"')

        print("\nPushing everything to GitHub...")
        push_success = run_cmd("git push -u origin main")

        if push_success:
            print("\n=========================================")
            print("Success! All the ERPNext application code has been pushed.")
            print(f"Check your repository: {repo_url.replace('.git', '')}")
            print("=========================================")
        else:
            print("\nThere was an issue pushing the code. Please check the terminal output above.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
