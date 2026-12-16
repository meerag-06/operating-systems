# Operating Systems – Practical Learning Project

A beginner-friendly Operating Systems project containing study notes, Python demonstrations of process and thread concepts, and a simple system-information script.

## Topics covered
- Operating System functions and types
- Kernel and system calls
- Process states and Process Control Block (PCB)
- CPU scheduling: FCFS, SJF, Priority, Round Robin
- Threads and concurrency
- Synchronization and critical sections
- Deadlocks and the four necessary conditions
- Memory management, paging and virtual memory
- File systems and disk scheduling basics

## Requirements
- Python 3.9+
- Windows, Linux, or macOS
- VS Code (recommended)

## Run the examples
Open the extracted folder in VS Code → Terminal → New Terminal.

System information:
```bash
python scripts/system_info.py
```

FCFS scheduling demonstration:
```bash
python labs/fcfs_scheduling.py
```

Threading demonstration:
```bash
python labs/thread_demo.py
```

## Suggested learning order
1. Read `docs/os_fundamentals.md`.
2. Run the FCFS scheduling example and compare the waiting/turnaround times.
3. Run the threading example.
4. Run the system information script.
5. Complete `docs/practice_exercises.md`.

## Safety and limitations
These are educational simulations. They do not change operating-system settings or manage real processes. Scheduling output depends on the sample data in the code.

## GitHub submission
Upload the extracted project folder to GitHub. Add screenshots of your actual program outputs and complete the report with your own observations.
