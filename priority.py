# Name: Bryan Vohn E. Atienza
# Section: BSIT 2-7

# PREEMPTIVE PRIORITY SCHEDULING
def preemptive_priority():
    num_processes = int(input("Enter the number of processes: "))

    process_data = []

    for i in range(num_processes):

        process_id = f"P{i + 1}"

        arrival_time = int(input(f"Enter Arrival Time for {process_id}: "))
        burst_time = int(input(f"Enter Burst Time for {process_id}: "))
        priority = int(input(f"Enter Priority for {process_id}: "))

        process_data.append({

            "process": process_id,
            "arrival_time": arrival_time,
            "burst_time": burst_time,
            "priority": priority,

            "remaining_time": burst_time,

            "completion_time": 0,
            "turnaround_time": 0,
            "waiting_time": 0
        })

    current_time = 0

    completed_processes = 0
    gantt_chart = []
    last_process = None

    while completed_processes < num_processes:

        available_processes = []

        for process in process_data:

            if (
                process["arrival_time"] <= current_time
                and process["remaining_time"] > 0
            ):
                available_processes.append(process)

        if not available_processes:

            if last_process != "IDLE":

                gantt_chart.append({
                    "process": "IDLE",
                    "start": current_time,
                    "end": current_time + 1
                })

            else:

                gantt_chart[-1]["end"] += 1

            current_time += 1

            last_process = "IDLE"

            continue

        current_process = min(available_processes,key=lambda x: (x["priority"],x["arrival_time"],int(x["process"][1:])))

        if last_process != current_process["process"]:
            gantt_chart.append({
                "process": current_process["process"],
                "start": current_time,
                "end": current_time + 1
            })

        else:
            gantt_chart[-1]["end"] += 1

        current_process["remaining_time"] -= 1

        current_time += 1

        last_process = current_process["process"]

        if current_process["remaining_time"] == 0:

            completed_processes += 1

            current_process["completion_time"] = current_time
            current_process["turnaround_time"] = current_process["completion_time"] - current_process["arrival_time"]
            current_process["waiting_time"] = current_process["turnaround_time"] - current_process["burst_time"]

    total_burst_time = sum(
        process["burst_time"]
        for process in process_data
    )

    total_completion_time = max(
        process["completion_time"]
        for process in process_data
    )

    cpu_utilization = (total_burst_time / total_completion_time) * 100

    print("\nNON-PREEMPTIVE PRIORITY SCHEDULING")
    print("-" * 100)

    print(
        f"{'Process':<10}"
        f"{'AT':<10}"
        f"{'BT':<10}"
        f"{'PR':<10}"
        f"{'CT':<10}"
        f"{'TAT':<10}"
        f"{'WT':<10}"
    )

    print("-" * 100)

    total_turnaround = 0
    total_waiting = 0

    for process in process_data:

        total_turnaround += process["turnaround_time"]
        total_waiting += process["waiting_time"]

        print(
            f"{process['process']:<10}"
            f"{process['arrival_time']:<10}"
            f"{process['burst_time']:<10}"
            f"{process['priority']:<10}"
            f"{process['completion_time']:<10}"
            f"{process['turnaround_time']:<10}"
            f"{process['waiting_time']:<10}"
        )

    print("-" * 100)

    print("\nGantt Chart:")

    for item in gantt_chart:
        print(f"| {item['process']} ", end="")

    print("|")

    print(gantt_chart[0]["start"], end="")

    for item in gantt_chart:
        print(f"{item['end']:>6}", end="")

    print()

    average_turnaround = total_turnaround / num_processes
    average_waiting = total_waiting / num_processes

    print(f"CPU Utilization: {cpu_utilization:.2f}%")
    print(f"\nAverage TAT: {average_turnaround:.2f}ms")
    print(f"Average WT: {average_waiting:.2f}ms")

# NON-PREEMPTIVE PRIORITY SCHEDULING
def non_preemptive_priority():
    num_processes = int(input("Enter the number of processes: "))

    process_data = []

    for i in range(num_processes):

        process_id = f"P{i + 1}"

        arrival_time = int(input(f"Enter Arrival Time for {process_id}: "))
        burst_time = int(input(f"Enter Burst Time for {process_id}: "))
        priority = int(input(f"Enter Priority for {process_id}: "))

        process_data.append({
            "process": process_id,
            "arrival_time": arrival_time,
            "burst_time": burst_time,
            "priority": priority,
            "completion_time": 0,
            "turnaround_time": 0,
            "waiting_time": 0
        })

    current_time = 0

    remaining_processes = process_data.copy()

    gantt_chart = []

    while remaining_processes:

        available_processes = []

        for process in remaining_processes:

            if process["arrival_time"] <= current_time:
                available_processes.append(process)

        if not available_processes:

            next_arrival = min(
                process["arrival_time"]
                for process in remaining_processes
            )

            gantt_chart.append({
                "process": "IDLE",
                "start": current_time,
                "end": next_arrival
            })

            current_time = next_arrival
            continue

        current_process = min(

            available_processes,

            key=lambda x: (
                x["priority"],
                x["arrival_time"],
                int(x["process"][1:])
            )
        )

        start_time = current_time

        current_process["completion_time"] = current_time + current_process["burst_time"]

        gantt_chart.append({
            "process": current_process["process"],
            "start": start_time,
            "end": current_process["completion_time"]
        })

        current_process["turnaround_time"] = current_process["completion_time"] - current_process["arrival_time"]
        current_process["waiting_time"] = current_process["turnaround_time"] - current_process["burst_time"]

        current_time = current_process["completion_time"]

        remaining_processes.remove(current_process)

    total_burst_time = sum(
        process["burst_time"]
        for process in process_data
    )

    total_completion_time = max(
        process["completion_time"]
        for process in process_data
    )

    cpu_utilization = (total_burst_time / total_completion_time) * 100

    print("\nNON-PREEMPTIVE PRIORITY SCHEDULING")
    print("-" * 100)

    print(
        f"{'Process':<10}"
        f"{'AT':<10}"
        f"{'BT':<10}"
        f"{'PR':<10}"
        f"{'CT':<10}"
        f"{'TAT':<10}"
        f"{'WT':<10}"
    )

    print("-" * 100)

    total_turnaround = 0
    total_waiting = 0

    for process in process_data:

        total_turnaround += process["turnaround_time"]
        total_waiting += process["waiting_time"]

        print(
            f"{process['process']:<10}"
            f"{process['arrival_time']:<10}"
            f"{process['burst_time']:<10}"
            f"{process['priority']:<10}"
            f"{process['completion_time']:<10}"
            f"{process['turnaround_time']:<10}"
            f"{process['waiting_time']:<10}"
        )

    print("-" * 100)

    print("\nGantt Chart:")

    for item in gantt_chart:
        print(f"| {item['process']} ", end="")

    print("|")

    print(gantt_chart[0]["start"], end="")

    for item in gantt_chart:
        print(f"{item['end']:>6}", end="")

    print()

    average_turnaround = total_turnaround / num_processes
    average_waiting = total_waiting / num_processes

    print(f"CPU Utilization: {cpu_utilization:.2f}%")
    print(f"\nAverage TAT: {average_turnaround:.2f}ms")
    print(f"Average WT: {average_waiting:.2f}ms")


print("PRIORITY CPU SCHEDULING SIMULATOR")
print("Press 1 for preemptive and 2 for non-preemptive")

while True:

    user_choice = int(input("Enter choice: "))

    if user_choice == 1:
        preemptive_priority()
        break

    elif user_choice == 2:
        non_preemptive_priority()
        break

    else:
        print("Invalid choice.")