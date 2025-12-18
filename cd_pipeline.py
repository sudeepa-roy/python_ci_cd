import subprocess
import sys

def run(cmd):
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        sys.exit("Pipeline failed")

run("pytest")
run("pip install .")
print("CD pipeline completed successfully")
