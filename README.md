# System Debug Tool 🔍

A Python-based tool for analyzing system logs, detecting errors, and summarizing issues to speed up troubleshooting.

## 🚀 Why I Built This
In production environments, logs grow quickly and make troubleshooting time-consuming.  
This tool helps quickly identify errors, warnings, and patterns to reduce time to resolution.

## ⚙️ Features
- Parse log files (Linux, application logs)
- Detect error and warning patterns
- Summarize key issues
- Count occurrences of common failures
- Easy-to-extend rule-based detection

## 🛠 Tech Stack
- Python 3
- Regex
- CLI-based tool

🔮 Future Improvements
	•	Add real-time log monitoring
	•	Export results to JSON
	•	Integrate with monitoring tools

## ▶️ Usage

```bash
python debug_tool.py logs.txt


- Example Output:

Errors found: 15
Warnings found: 8

Top Issues:
- Connection timeout (7 times)
- Authentication failure (5 times)

