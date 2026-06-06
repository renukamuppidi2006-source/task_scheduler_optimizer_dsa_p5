import heapq

class Scheduler:

    def __init__(self,tasks):
        self.tasks = tasks

    def optimize(self):

        heap = []

        for task in self.tasks:

            heapq.heappush(
                heap,
                (
                    -task.priority,
                    task.deadline,
                    task
                )
            )

        completed = []
        missed = []

        current_time = 0
        total_profit = 0

        while heap:

            _,_,task = heapq.heappop(heap)

            finish_time = (
                current_time +
                task.duration
            )

            if finish_time <= task.deadline:

                completed.append(
                    (
                        task,
                        current_time,
                        finish_time
                    )
                )

                total_profit += task.profit

                current_time = finish_time

            else:
                missed.append(task)

        return (
            completed,
            missed,
            total_profit
        )


