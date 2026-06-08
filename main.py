import heapq
import matplotlib.pyplot as plt

# ===============================
# TASK DATA MODEL (CORE CLASS)
# ===============================

class Task:
    def __init__(self, name, priority, deadline, duration, profit):
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.duration = duration
        self.profit = profit

    def __repr__(self):
        return f"Task({self.name}, P:{self.priority}, D:{self.deadline}, T:{self.duration}, Profit:{self.profit})"
    
    # ===============================
# SAMPLE TASK INPUT (TEST DATA)
# ===============================

tasks = [
    Task("Task A", 5, 10, 3, 100),
    Task("Task B", 3, 8, 2, 50),
    Task("Task C", 8, 15, 5, 200),
    Task("Task D", 6, 12, 4, 120),
    Task("Task E", 4, 6, 1, 30),
]

# Print to verify
for t in tasks:
    print(t)
    
# ===============================
# PRIORITY FUNCTION (GREEDY RULE)
# ===============================

def task_priority(task):
    # Higher value = higher priority in scheduling
    return (task.priority * 2) + task.profit

# ===============================
# TASK SCHEDULER (CORE ENGINE)
# ===============================

class TaskScheduler:
    def __init__(self, tasks):
        self.tasks = tasks
        self.heap = []
        self.time = 0
        self.schedule = []
        self.missed = []
        self.total_profit = 0

    def task_priority(self, task):
        return (task.priority * 2) + task.profit

    def build_heap(self):
        import heapq
        for task in self.tasks:
            heapq.heappush(self.heap, (-self.task_priority(task), task))

    def run_scheduler(self):
        import heapq

        while self.heap:
            _, task = heapq.heappop(self.heap)

            # Check if task can be completed before deadline
            if self.time + task.duration <= task.deadline:
                start = self.time
                end = self.time + task.duration

                self.schedule.append((task.name, start, end))
                self.time = end
                self.total_profit += task.profit

            else:
                self.missed.append(task.name)

    def print_report(self):
        print("\n==============================")
        print("OPTIMIZED TASK SCHEDULE")
        print("==============================")

        schedule_text = ""
        for s in self.schedule:
            line = f"{s[0]} -> Start: {s[1]} | End: {s[2]}"
            print(line)
            schedule_text += line + "\n"


        print("\nTASK BREAKDOWN:")
        print("Name | Start | End | Profit")

        for s in self.schedule:
            name, start, end = s
            print(f"{name} | {start} | {end} | DONE")


        print("\n==============================")
        print("MISSED TASKS")
        print("==============================")

        print(self.missed)

        print("\n==============================")
        print("TOTAL PROFIT")
        print("==============================")

        print(self.total_profit)
        efficiency = (len(self.schedule) / len(self.tasks)) * 100
        print(f"\nEFFICIENCY SCORE: {efficiency:.2f}%")


        print("\n==============================")
        print("COMPARISON")
        print("==============================")

        print(f"Total Tasks: {len(self.tasks)}")
        print(f"Scheduled: {len(self.schedule)}")
        print(f"Missed: {len(self.missed)}")
        
        print(f"Profit Achieved: {self.total_profit}")


        # ===============================
        # SAVE TO FILES
        # ===============================

        with open("outputs/schedule.txt", "w") as f:
            f.write("OPTIMIZED SCHEDULE\n")
            f.write(schedule_text)

        with open("outputs/report.txt", "w") as f:
            f.write("MISSED TASKS:\n")
            f.write(str(self.missed) + "\n\n")
            f.write(f"TOTAL PROFIT: {self.total_profit}\n")
            
            
            
            
    def draw_gantt_chart(self):
        import matplotlib.pyplot as plt

        if not self.schedule:
            print("No schedule to display")
            return

        tasks = [s[0] for s in self.schedule]
        start_times = [s[1] for s in self.schedule]
        end_times = [s[2] for s in self.schedule]
        durations = [end_times[i] - start_times[i] for i in range(len(self.schedule))]

        plt.figure(figsize=(10, 5))

        for i, task in enumerate(tasks):
            plt.barh(task, durations[i], left=start_times[i])

        plt.xlabel("Time")
        plt.ylabel("Tasks")
        plt.title("Task Scheduling Gantt Chart")
        plt.grid(True)

        plt.tight_layout()
        plt.savefig("outputs/gantt_chart.png")
        plt.show()        
        
# ===============================
# RUN SYSTEM
# ===============================

scheduler = TaskScheduler(tasks)
scheduler.build_heap()
scheduler.run_scheduler()
scheduler.print_report()
scheduler.draw_gantt_chart()
