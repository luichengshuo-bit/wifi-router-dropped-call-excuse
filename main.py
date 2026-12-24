"""make.fun bounty entry: The funniest one-line excuse your Wi-Fi router gave for dropping your call."""

import os

ENTRY_TEXT = "I dropped your call because the smart fridge actually appreciates my 5GHz band."

def main():
    output_dir = "/output"
    file_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {file_path}")
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
