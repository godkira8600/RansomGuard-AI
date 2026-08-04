import os
import time

TEST_FOLDER = "tests/Documents"

def rename_files():
    files = os.listdir(TEST_FOLDER)
    for file in files:
        old_path = os.path.join(TEST_FOLDER, file)
        if not os.path.isfile(old_path):
            continue
        if not file.endswith(".locked"):
            continue
        name,extension = os.path.splitext(file)
        LOCK_EXT = ".locked"
        new_name = name + LOCK_EXT
        new_path = os.path.join(TEST_FOLDER, new_name)
        try:
            os.rename(old_path, new_path)
        except Exception as e:
            print(f"Error Renaming {file} : {e}")
        time.sleep(0.2)
        print(f"Renamed: {file} -> {new_name}")

def modify_files():
    files = os.listdir(TEST_FOLDER)
    for file in files:
        file_path = os.path.join(TEST_FOLDER, file)
        if not os.path.isfile(file_path):
            continue
        if not file.endswith(".txt"):
            continue
        with open(file_path, "a") as f:
            f.write("\n=== RansomGuard AI Simulation ===")
            time.sleep(0.2)
        print(f"Modified: {file}")


def create_files():
    for i in range(5):
        filename = f"simulation_{i}.txt"
        file_path = os.path.join(TEST_FOLDER, filename)
        with open(file_path, "w") as f:
            f.write(f"This is a safe ransomware sim file {i}")
        time.sleep(0.2)
        print(f"Created: {filename}")

def run_simulation():
    print("Starting RansomGuard AI Simulation....")

    modify_files()
    create_files()
    rename_files()

    print("Simulation Complete.")

if __name__ == "__main__":
        run_simulation()