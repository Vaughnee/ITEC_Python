# Name: Bryan Vohn E. Atienza
# Section: BSIT 2-7

# PREEMPTIVE PRIORITY SCHEDULING
def preemptive_priority(num_processes):

    process_data = []

    for i in range(num_processes):
        
        process_id = f"P{i + 1}"

        while True:
            try:
                arrival_time = int(input(f"Enter AT for {process_id}: "))

                if arrival_time < 0:
                    print("Invalid! AT cannot be negative.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

        while True:
            try:
                burst_time = int(input(f"Enter BT for {process_id}: "))

                if burst_time < 1:
                    print("Invalid! BT cannot be less than 1.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

        while True:
            try:
                priority = int(input(f"Enter PR for {process_id}: "))

                if priority < 1:
                    print("Invalid! PR cannot be less than 1.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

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

    print("\n=== Preemptive Priority Scheduling ===")
    print("")

    print(
        f"{'Process':<10}"
        f"{'AT':<10}"
        f"{'BT':<10}"
        f"{'Priority':<10}"
        f"{'CT':<10}"
        f"{'TAT':<10}"
        f"{'WT':<10}"
    )

    print("-" * 70)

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

    print("\nGantt Chart:")

    for item in gantt_chart:
        print(f"| {item['process']} ", end="")

    print("|")

    print(gantt_chart[0]["start"], end="")

    for item in gantt_chart:
        print(f"{item['end']:>6}", end="")

    print("\n")

    average_turnaround = total_turnaround / num_processes
    average_waiting = total_waiting / num_processes

    print(f"CPU Utilization : {total_burst_time}/{total_completion_time} x 100 = {cpu_utilization:.2f}%")
    print(f"Average TAT     : {total_turnaround}/{num_processes} = {average_turnaround:.2f}ms")
    print(f"Average WT      : {total_waiting}/{num_processes} = {average_waiting:.2f}ms")

# NON-PREEMPTIVE PRIORITY SCHEDULING
def non_preemptive_priority():

    process_data = []

    for i in range(num_processes):

        process_id = f"P{i + 1}"

        while True:
            try:
                arrival_time = int(input(f"Enter AT for {process_id}: "))

                if arrival_time < 0:
                    print("Invalid! AT cannot be negative.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

        while True:
            try:
                burst_time = int(input(f"Enter BT for {process_id}: "))

                if burst_time < 1:
                    print("Invalid! BT cannot be less than 1.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

        while True:
            try:
                priority = int(input(f"Enter PR for {process_id}: "))

                if priority < 1:
                    print("Invalid! PR cannot be less than 1.")
                else:
                    break
            except ValueError:
                print("Invalid! Please enter a number.")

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

    print("\n=== Non-Preemptive Priority Scheduling ===")
    print("")

    print(
        f"{'Process':<10}"
        f"{'AT':<10}"
        f"{'BT':<10}"
        f"{'Priority':<10}"
        f"{'CT':<10}"
        f"{'TAT':<10}"
        f"{'WT':<10}"
    )

    print("-" * 70)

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

    print("\nGantt Chart:")

    for item in gantt_chart:
        print(f"| {item['process']} ", end="")

    print("|")

    print(gantt_chart[0]["start"], end="")

    for item in gantt_chart:
        print(f"{item['end']:>6}", end="")

    print("\n")

    average_turnaround = total_turnaround / num_processes
    average_waiting = total_waiting / num_processes

    print(f"CPU Utilization : {total_burst_time}/{total_completion_time} x 100 = {cpu_utilization:.2f}%")
    print(f"Average TAT     : {total_turnaround}/{num_processes} = {average_turnaround:.2f}ms")
    print(f"Average WT      : {total_waiting}/{num_processes} = {average_waiting:.2f}ms")

# HERE IS THE MAIN CODE FOR RUNNING
print("PRIORITY CPU SCHEDULING SIMULATOR")
print("Press 1 for preemptive and 2 for non-preemptive")

while True:
    try:
        user_choice = int(input("Enter choice: "))

        if user_choice not in [1, 2]:
            print("Invalid choice.")
            continue

        num_processes = int(input("How many processes do you want? "))

        if num_processes <= 0:
            print("Processes should be greater than 0")
            continue

        break

    except ValueError:
        print("Invalid! Please enter a number.")

if user_choice == 1:
    preemptive_priority(num_processes)

elif user_choice == 2:
    non_preemptive_priority(num_processes)

else:
    print("Invalid choice.")