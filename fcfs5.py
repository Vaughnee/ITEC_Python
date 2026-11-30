# FCFS (First Come First Served) Scheduling Algorithm

num_processes = int(input("Enter the number of processes: "))

process_data = []

# Input
for i in range(num_processes):
    process_id = f"P{i + 1}"

    arrival_time = int(input(f"Enter Arrival Time for {process_id}: "))
    burst_time = int(input(f"Enter Burst Time for {process_id}: "))

    process_data.append({
        "process": process_id,
        "arrival_time": arrival_time,
        "burst_time": burst_time,
        "completion_time": 0,
        "turnaround_time": 0,
        "waiting_time": 0
    })

# Sort temporarily for FCFS computation
sorted_processes = sorted(process_data, key=lambda x: x["arrival_time"])

current_time = 0

# Calculate CT, TAT, WT
for process in sorted_processes:
    if current_time < process["arrival_time"]:
        current_time = process["arrival_time"]

    process["completion_time"] = current_time + process["burst_time"]
    process["turnaround_time"] = (process["completion_time"] - process["arrival_time"])
    process["waiting_time"] = (process["turnaround_time"] - process["burst_time"])

    current_time = process["completion_time"]

# Calculate CPU Utilization
total_burst_time = 0

for process in process_data:
    total_burst_time += process["burst_time"]

total_completion_time = max(
    process["completion_time"]
    for process in process_data
)

cpu_utilization = (total_burst_time / total_completion_time) * 100

# Display Results
print("\nFCFS Scheduling Result")
print("-" * 110)

print(
    f"{'Process':<10}"
    f"{'Arrival Time':<15}"
    f"{'Burst Time':<15}"
    f"{'Completion Time':<20}"
    f"{'Turnaround Time':<20}"
    f"{'Waiting Time':<15}"
)

print("-" * 110)

total_turnaround = 0
total_waiting = 0

# Display in original order (P1, P2, P3...)
for process in process_data:
    total_waiting += process["waiting_time"]
    total_turnaround += process["turnaround_time"]

    print(
        f"{process['process']:<10}"
        f"{process['arrival_time']:<15}"
        f"{process['burst_time']:<15}"
        f"{process['completion_time']:<20}"
        f"{process['turnaround_time']:<20}"
        f"{process['waiting_time']:<15}"
    )

# Gantt Chart
print("\nGantt Chart")
print("-" * 110)

# Display process boxes
print("|", end="")
for process in sorted_processes:
    print(f"  {process['process']}  |", end="")
print()

# Display timeline
print("0", end="")
for process in sorted_processes:
    print(f"{process['completion_time']:>7}", end="")
print()

average_turnaround = total_turnaround / num_processes
average_waiting = total_waiting / num_processes

print("-" * 110)
print(f"Average Turnaround Time: {average_turnaround:.2f}")
print(f"Average Waiting Time: {average_waiting:.2f}")
print(f"CPU Utilization: {cpu_utilization:.2f}%")