class Task:

    def __init__(
        self,
        task_id,
        task_name,
        priority,
        deadline,
        duration,
        profit
    ):
        self.task_id = task_id
        self.task_name = task_name
        self.priority = int(priority)
        self.deadline = int(deadline)
        self.duration = int(duration)
        self.profit = int(profit)