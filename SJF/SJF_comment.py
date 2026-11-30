# SJF (Shortest Job First) Scheduling Algorithm

# So, Non-preemptive version to.
# Non-preemptive means TATAPUSIN NIYA MUNA ANG BUONG PROCESS BAGO LUMIPAT SA IBANG PROCESS


# Line 8 - basically input lang yan pre
num_processes = int(input("Enter the number of processes: "))

# Line 11 gumawa/initialized lang tayo ng LIST... or parang arraylist/array sa Java
process_data = []

# For loop. Gagana sya paulit-ulit base sa kung ilan ang ininput mo sa line 8
for i in range(num_processes):
    process_id = f"P{i + 1}"

    arrival_time = int(input(f"Enter Arrival Time for {process_id}: "))
    burst_time = int(input(f"Enter Burst Time for {process_id}: "))

    # yung list kanina sa Line 8 pwede siya gawing DICTIONARY
    # simple lang siya intindihin.

    # "process" -> parang VARIABLE NAME | makikita mo yung "process" sa line 29
    #  : -> taga paghiwalay             | makikita mo yung ":" sa line 29
    # process_id galing yan sa line 15  | makikita mo yung "process_id" sa line 29

    # APPEND means ilagay sa loob niya
    process_data.append({ 
        "process": process_id,
        "arrival_time": arrival_time,
        "burst_time": burst_time,
        "completion_time": 0,
        "turnaround_time": 0,
        "waiting_time": 0
    })

current_time = 0 # syempre laging sa ZERO ang start sa gantt chart diba?

remaining_processes = process_data.copy() # cinopy natin yung process_data. Tapos, pinangalanan na remaining_processes

gantt_chart = [] # Initialized muna. EMPTY pa to

while remaining_processes: # since same yung remaining_processes at process_data ng laman since cinopy lang siya. Kung ilan ang ininput ni user sa line 8 ganon karami ang loops na gagawin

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
        continue # yung WHILE LOOP hanggang dito lang, babalik ulit yan sa taas depende sa dami ng ininput ni user sa line 8

    current_process = min(available_processes, key=lambda x: x["burst_time"]) # gumawa tayo ng bagong variable named "current_process" tapos naka sorted sya base sa ['burst_time'] tapos mapapansin mo may min() ibigsabihin. Naka-sorted sa pinakamababang ['burst_time']

    start_time = current_time

    # ETO PRE FORMULA SUBSITUTION LANG TO PRE. NAARAL NA NATIN  TO AT FAMILIAR KANA DIYAN
    # Yung B.A.B mnenomic natin

    # COMPLETION_TIME = CT + BT | makikita to sa line 76
    # TURNAROUND_TIME = CT - AT | makikita to sa line 84
    # WAITING_TIME = TT - BT    | makikita to sa line 85
    current_process["completion_time"] = current_time + current_process["burst_time"]

    gantt_chart.append({
        "process": current_process['process'],
        "start": start_time,
        "end": current_process['completion_time']
    })

    current_process["turnaround_time"] = current_process["completion_time"] - current_process["arrival_time"]
    current_process["waiting_time"] = current_process["turnaround_time"] - current_process["burst_time"]
    
    current_time = current_process["completion_time"]

    remaining_processes.remove(current_process)



total_burst_time = 0 # nag-initialized lang tayo ng variable. Which is total_burst_time

for process in process_data:
    total_burst_time += process["burst_time"] # i-add yung BT ng paulit-ulit hanggang maubos ni FOR LOOP. Sp, makukuha natin ang total BT

# Dito naman sa Line 100 gumamit tayo ng max() para makuha ang highest Completion_Time
# Medyo mali nga ako dito sa name ng variable, dapat siguro highest_CT name nyan imbis na total_completion_time
total_completion_time = max(
    process["completion_time"]
    for process in process_data
)

# Formula ulit to pre ng CPU UTILIZATION
# kaya tayo nag gawa ng total_burst_time sa line 93 para magamit natin sa pagsosolve sa CPU UTIL
cpu_utilization = (total_burst_time / total_completion_time) * 100






# ================================================================================================================
#                  IHIWALAY NATIN YUNG ILALIM NA PART KASI PURO PRINT LANG NG RESULT YAN PRE
# ================================================================================================================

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