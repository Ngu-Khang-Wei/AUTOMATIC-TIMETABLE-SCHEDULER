from timetable_maker import TimeTableUI
from flask import Flask, request, render_template, jsonify
import datetime
from copy import deepcopy
import threading
import webbrowser

app = Flask(__name__)
day_to_index = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}
result = []
gap_size = None
result_length = 5

@app.route("/")
def main():
    return render_template("config.html")

@app.route("/allocate", methods = ['POST'])
def allocate():
    data = request.get_json()
    first_date = data.get("firstDate")
    time_intervals = data.get("intervalList")
    tasks = data.get("taskList")
    result = None

    # print(time_intervals)
    # print(tasks)
    try:
        result = pre_process(time_intervals, tasks)
        # print(result)
        threading.Thread(target=run_dash, args=(result, first_date), daemon=True).start()
    except AssertionError as e:
        # print("this should be printed")
        return jsonify(success = False, message = str(e)), 400
    else:
        return jsonify(success = True), 200


def run_dash(timetables, first_date):
    TimeTableUI(timetables, first_date)



def pre_process(time_intervals, tasks):
    total_interval_duration = 0
    total_task_duration = 0

    for time_inverval in time_intervals:
        time_inverval[0] = day_to_index[time_inverval[0]]
        starttime_string = time_inverval[1].split(":")
        endtime_string = time_inverval[2].split(":")
        start_time = datetime.time(hour = int(starttime_string[0]), minute = int(starttime_string[1]))
        end_time = datetime.time(hour = int(endtime_string[0]), minute = int(endtime_string[1]))
        time_inverval[1] = datetime.datetime.combine(datetime.datetime.today(), start_time)
        time_inverval[2] = datetime.datetime.combine(datetime.datetime.today(), end_time)
        total_interval_duration += (time_inverval[2] - time_inverval[1]).total_seconds() / 3600

    for task in tasks:
        task[1] = int(task[1])
        total_task_duration += task[1]

    time_intervals.sort(key = lambda x : (x[2] - x[1]))
    tasks.sort(key = lambda x : x[1], reverse = True)


    gap = (total_interval_duration - total_task_duration) / ((2 if len(tasks) == 1 else len(tasks)) - 1)
    assert gap >= 0, "Gap size cannot be negative"
    if gap < 0:
        return None
    gap = get_precise_gap(gap)


    duplicates = [0]
    schedule = [[None] for _ in range(len(time_intervals))]
    def allocate(task_index, count, temp):
        for interval_index in range(len(time_intervals)):
            current_allocation = check(task_index, interval_index, gap_size / 100)

            if current_allocation:
                temp.append(current_allocation)
                if schedule[interval_index][-1] == None:
                    schedule[interval_index][0] = (time_intervals[interval_index][0], tasks[task_index], current_allocation[3])
                else:
                    schedule[interval_index].append((time_intervals[interval_index][0], tasks[task_index], current_allocation[3]))

                if count + 1 == len(tasks):
                    normalized = tuple(sorted(
                        (task[1], task[2].isoformat(), task[3].isoformat())
                        for task in temp
                    ))

                    if normalized not in seen:
                        seen.add(normalized)
                        result.append(deepcopy(temp))
                        if len(result) == result_length:
                            return
                    # else:
                        # duplicates[0] +=1

                    # result.append(deepcopy(temp))

                    # if len(result) == 5:
                    #     # print(f"And the result is {result}")
                    #     for i in range(1):
                    #         result[i].sort(key = lambda x : (x[1], x[2]))
                    #         for task in result[i]:
                    #             print(task)
                    #         print("\n\n")

                    #     # for row in schedule:
                    #     #     print(row)
                    #     print(f"The total duplicates is {duplicates[0]}")
                    #     exit()

                else:
                    allocate(task_index + 1, count + 1, temp)
                    if len(result) == result_length:
                        return

                temp.pop()
                schedule[interval_index].pop()
                if not len(schedule[interval_index]): 
                    schedule[interval_index].append(None)




    def check(task_index, interval_index, gap_size):
        start_time = end_time = None
        previous_allocation = schedule[interval_index][-1]

        if previous_allocation == None:
            start_time = time_intervals[interval_index][1]
            end_time = start_time + datetime.timedelta(hours=tasks[task_index][1])
        else:
            start_time = previous_allocation[-1] + datetime.timedelta(hours=gap_size)
            end_time = start_time + datetime.timedelta(hours=tasks[task_index][1])

        if end_time > time_intervals[interval_index][2]:
            return None
        return (tasks[task_index][0], time_intervals[interval_index][0], start_time, end_time)
    
    seen = set()
    for size in range(int(gap * 100), -1, -25):
        gap_size = size
        allocate(0, 0, [])
        if len(result) == result_length:
            break
    return result
            


def get_precise_gap(hours):
    dec = hours - int(hours)

    if dec == 0:
        return hours
    elif dec < 0.5:
        return int(hours) + 0.25
    elif dec >= 0.5 and dec < 0.75:
        return int(hours) + 0.5
    else:
        return int(hours) + 0.75

if __name__ == "__main__":
    threading.Timer(1, lambda: webbrowser.open_new("http://127.0.0.1:5000/")).start()
    app.run(debug=True, use_reloader = False)