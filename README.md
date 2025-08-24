# Agent-One

A simple AI agent with file system access and Python execution capabilities, designed for educational exploration of tool use and function chaining.

---

## Features

* **File Exploration**:
    List files and directories to discover resources.

* **File Reading**:
    Open and read text file contents.

* **File Writing**:
    Write or append content to files for generating code snippets or logs.

* **Python Execution**:
    Directly execute Python scripts with optional arguments.

---

## Security Considerations

* **Low Restraints**: No strict validation on file names, paths, or execution, risking file overwrite or arbitrary code execution.
* **Recommendation**: Run in a sandbox, container, or virtual machine rather than on production systems.

---

## Getting Started

1. Clone the repository:
     ```bash
     git clone https://github.com/binesh-b0/agent-one.git
     cd agent-one
     ```
2. Run the agent:
     ```bash
     python main.py
     ```

---

## Disclaimer

Agent-One is for educational purposes. Use it responsibly and do not deploy it in critical or production environments.
