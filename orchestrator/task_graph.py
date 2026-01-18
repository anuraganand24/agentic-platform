from typing import List, Dict
from models.schemas import Task

def topological_sort(tasks: List[Task]) -> List[Task]:
    task_map = {t.id: t for t in tasks}
    visited, order = set(), []

    def dfs(task_id):
        if task_id in visited:
            return
        visited.add(task_id)
        for dep in task_map[task_id].depends_on or []:
            dfs(dep)
        order.append(task_map[task_id])

    for task in tasks:
        dfs(task.id)

    return order
