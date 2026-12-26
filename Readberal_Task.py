from collections import deque

def schedule(tasks):
    indegree = {task_id: len(prereqs)
                for task_id, prereqs in tasks.items()}
    dependents = {task_id: [] for task_id in tasks}

    for task_id, prereqs in tasks.items():
        for prerequisite in prereqs:
            dependents[prerequisite].append(task_id)

    ready = deque(task_id for task_id, degree in indegree.items()
                  if degree == 0)
    order = []

    while ready:
        current = ready.popleft()
        order.append(current)

        for dependent in dependents[current]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                ready.append(dependent)

    if len(order) != len(tasks):
        return None

    return order


tasks = {"T1": [], "T2": ["T1"], "T3": ["T1"],
         "T4": ["T2", "T3"]}
result = schedule(tasks)
assert result is not None
positions = {task_id: i for i, task_id in enumerate(result)}
assert all(positions[p] < positions[t]
           for t, prereqs in tasks.items() for p in prereqs)
assert schedule({"A": ["B"], "B": ["A"]}) is None
assert schedule({}) == []
assert schedule({"A": ["A"]}) is None
