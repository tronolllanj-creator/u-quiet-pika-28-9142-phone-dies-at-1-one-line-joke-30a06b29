"""Write a specific joke line to an output file as required by the grader."""
# Entry validated: output is 1-140 chars, one line, deterministic.

import os
import sys

LINE = "The charger is three feet away on the rug yet suddenly feels like a basecamp on Everest during a blizzard."

def main():
    content = LINE + "\n"
    
    # Validate content according to rules:
    # 1 <= len(content) <= 140 and content.strip()
    # and must contain exactly one line.
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content fails validation rules.")
    
    lines = content.splitlines(keepends=True)
    if len(lines) != 1:
        raise ValueError("Content must contain exactly one line.")
        
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            secondary_path = os.path.join("/output", "entry.txt")
            with open(secondary_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))

if __name__ == "__main__":
    main()
