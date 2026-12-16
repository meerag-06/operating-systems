"""First Come, First Served CPU scheduling simulation."""

processes = [
    {"pid": "P1", "arrival": 0, "burst": 5},
    {"pid": "P2", "arrival": 1, "burst": 3},
    {"pid": "P3", "arrival": 2, "burst": 2},
]

def main():
    current_time = 0
    total_waiting = 0
    total_turnaround = 0

    print("PID  Arrival  Burst  Start  Completion  Waiting  Turnaround")
    for process in sorted(processes, key=lambda item: item["arrival"]):
        start = max(current_time, process["arrival"])
        completion = start + process["burst"]
        waiting = start - process["arrival"]
        turnaround = completion - process["arrival"]

        print(f'{process["pid"]:<4} {process["arrival"]:<8} '
              f'{process["burst"]:<6} {start:<6} {completion:<11} '
              f'{waiting:<8} {turnaround}')

        current_time = completion
        total_waiting += waiting
        total_turnaround += turnaround

    count = len(processes)
    print(f"\nAverage waiting time: {total_waiting / count:.2f}")
    print(f"Average turnaround time: {total_turnaround / count:.2f}")

if __name__ == "__main__":
    main()
