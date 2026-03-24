new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

print("Исходное состояние:")
print("new_tasks:", new_tasks)
print("completed_tasks:", completed_tasks)
print("-" * 30)
completed_tasks.append(new_tasks.pop(new_tasks.index('task_005')))
print("После переноса task_005:")
print("new_tasks:", new_tasks)
print("completed_tasks:", completed_tasks)
print("-" * 30)
new_tasks.remove('task_007')
print("После удаления task_007:")
print("new_tasks:", new_tasks)
print("completed_tasks:", completed_tasks)
print("-" * 30)
next_priority_task = new_tasks[-1]
print("Следующая в работе задача (с поднятым приоритетом):", next_priority_task)