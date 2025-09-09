import os
import subprocess

def run_test(file):
    print(f"[TEST] Running {file}...")
    try:
        result = subprocess.run(
            ["python", "main.py", os.path.join("tests", file)],
            capture_output=True,
            text=True,
            check=True
        )
        print("[OUTPUT]")
        print(result.stdout.strip())
        print("-" * 40)
    except subprocess.CalledProcessError as e:
        print("[ERROR]")
        print(e.stderr.strip())
        print("-" * 40)

def main():
    test_files = [f for f in os.listdir("tests") if f.endswith(".minilang")]
    for file in test_files:
        run_test(file)

if __name__ == "__main__":
    main()
