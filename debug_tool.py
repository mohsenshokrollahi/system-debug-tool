---

## ✅ Minimal Python Starter (put in `debug_tool.py`)

```python
import re
import sys

def analyze_logs(file_path):
    errors = 0
    warnings = 0

    patterns = {
        "timeout": r"timeout",
        "auth_failure": r"authentication failed",
    }

    counts = {key: 0 for key in patterns}

    with open(file_path, "r") as f:
        for line in f:
            if "error" in line.lower():
                errors += 1
            if "warning" in line.lower():
                warnings += 1

            for key, pattern in patterns.items():
                if re.search(pattern, line, re.IGNORECASE):
                    counts[key] += 1

    print(f"Errors found: {errors}")
    print(f"Warnings found: {warnings}\n")

    print("Top Issues:")
    for key, count in counts.items():
        print(f"- {key}: {count} times")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python debug_tool.py <logfile>")
    else:
        analyze_logs(sys.argv[1])
