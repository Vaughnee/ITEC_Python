# Name: Bryan Vohn E. Atienza
# Section: BSIT 2-7
# ROUND ROBIN SCHEDULING

def round_robin(num_processes):
    process_data = []

    while True:
        try:
            time_quantum = int(input("Enter the time quantum: "))
            if time_quantum < 1:
                print("Invalid! Time quantum cannot be less than 1.")
            else:
                break
        except ValueError:
            print("Invalid! Please enter a number.")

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

        process_data.append({
            "process": process_id,
            "arrival_time": arrival_time,
            "burst_time": burst_time,
            "remaining_time": burst_time,
            "completion_time": 0,
            "turnaround_time": 0,
            "waiting_time": 0
        })

    current_time = 0
    completed_processes = 0
    gantt_chart = []
    ready_queue = []
    added_processes = set()

    while completed_processes < num_processes:

        for process in process_data:
            if (
                process["arrival_time"] <= current_time
                and process["process"] not in added_processes
            ):
                ready_queue.append(process)
                added_processes.add(process["process"])

        if not ready_queue:

            future_processes = [
                process for process in process_data
                if process["remaining_time"] > 0
                and process["arrival_time"] > current_time
            ]

            if future_processes:
                next_arrival = min(
                    process["arrival_time"]
                    for process in future_processes
                )

                gantt_chart.append({
                    "process": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

                current_time = next_arrival
                continue

        current_process = ready_queue.pop(0)

        execution_time = min(
            time_quantum,
            current_process["remaining_time"]
        )

        start_time = current_time
        end_time = current_time + execution_time

        gantt_chart.append({
            "process": current_process["process"],
            "start": start_time,
            "end": end_time
        })

        current_process["remaining_time"] -= execution_time
        current_time = end_time

        for process in process_data:
            if (
                process["arrival_time"] <= current_time
                and process["process"] not in added_processes
            ):
                ready_queue.append(process)
                added_processes.add(process["process"])

        if current_process["remaining_time"] > 0:
            ready_queue.append(current_process)
        else:
            completed_processes += 1

            current_process["completion_time"] = current_time
            current_process["turnaround_time"] = (
                current_process["completion_time"]
                - current_process["arrival_time"]
            )
            current_process["waiting_time"] = (
                current_process["turnaround_time"]
                - current_process["burst_time"]
            )

    total_burst_time = sum(
        process["burst_time"]
        for process in process_data
    )

    total_completion_time = max(
        process["completion_time"]
        for process in process_data
    )

    cpu_utilization = (
        total_burst_time / total_completion_time
    ) * 100

    print(f"\n=== Round Robin Scheduling (Time Quantum = {time_quantum}) ===")
    print("")

    print(
        f"{'Process':<10}"
        f"{'AT':<10}"
        f"{'BT':<10}"
        f"{'CT':<10}"
        f"{'TAT':<10}"
        f"{'WT':<10}"
    )

    print("-" * 60)

    total_turnaround = 0
    total_waiting = 0

    for process in process_data:

        total_turnaround += process["turnaround_time"]
        total_waiting += process["waiting_time"]

        print(
            f"{process['process']:<10}"
            f"{process['arrival_time']:<10}"
            f"{process['burst_time']:<10}"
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

    average_turnaround = (
        total_turnaround / num_processes
    )

    average_waiting = (
        total_waiting / num_processes
    )

    print(
        f"CPU Utilization : {total_burst_time}/{total_completion_time} x 100 = {cpu_utilization:.2f}%"
    )

    print(
        f"Average TAT     : {total_turnaround}/{num_processes} = {average_turnaround:.2f}ms"
    )

    print(
        f"Average WT      : {total_waiting}/{num_processes} = {average_waiting:.2f}ms"
    )


print("ROUND ROBIN CPU SCHEDULING SIMULATOR")

while True:
    try:
        num_processes = int(
            input("How many processes do you want? ")
        )

        if num_processes <= 0:
            print("Processes should be greater than 0")
            continue

        break

    except ValueError:
        print("Invalid! Please enter a number.")

round_robin(num_processes)