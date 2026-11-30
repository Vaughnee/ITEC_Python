# SJF (Shortest Job First) Scheduling Algorithm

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

current_time = 0

completed_processes = []
remaining_processes = process_data.copy()

gantt_chart = []

while remaining_processes:

    available_processes = []

    for process in remaining_processes:
        if process['arrival_time'] <= current_time:
            available_processes.append(process)

    if not available_processes:
        next_arrival = min(
            process['arrival_time']
            for process in remaining_processes
        )

        gantt_chart.append({
            "process": "IDLE",
            "start": current_time,
            "end": next_arrival
        })

        current_time = next_arrival
        continue

    current_process = min(available_processes, key=lambda x: x["burst_time"])

    start_time = current_time

    current_process["completion_time"] = current_time + current_process["burst_time"]

    gantt_chart.append({
        "process": current_process['process'],
        "start": start_time,
        "end": current_process['completion_time']
    })

    current_process["turnaround_time"] = current_process["completion_time"] - current_process["arrival_time"]
    current_process["waiting_time"] = current_process["turnaround_time"] - current_process["burst_time"]
    
    current_time = current_process["completion_time"]

    completed_processes.append(current_process)
    remaining_processes.remove(current_process)

total_burst_time = 0

for process in process_data:
    total_burst_time += process["burst_time"]

total_completion_time = max(
    process["completion_time"]
    for process in process_data
)

cpu_utilization = (
total_burst_time / total_completion_time) * 100

print("\nSJF Scheduling Result")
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

print("\nGantt Chart")
print("-" * 110)

# Process row
for item in gantt_chart:
    print("+----------", end="")
print("+")
    
for item in gantt_chart:
    print(f"|{item['process']:^10}", end="")
print("|")

for item in gantt_chart:
    print("+----------", end="")
print("+")

# Time row
print(f"{gantt_chart[0]['start']:<11}", end="")

for item in gantt_chart:
    print(f"{item['end']:<11}", end="")
print()

average_turnaround = total_turnaround / num_processes
average_waiting = total_waiting / num_processes

print("-" * 110)
print(f"Average Turnaround Time: {average_turnaround:.2f}ms")
print(f"Average Waiting Time: {average_waiting:.2f}ms")
print(f"CPU Utilization: {cpu_utilization:.2f}%")