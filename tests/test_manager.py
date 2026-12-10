from task_manager.manager import TaskManager

def test_add_task():
    manager = TaskManager()
    manager.add_task("Build Agent Harness")

    assert len(manager.tasks) == 1
    assert manager.tasks[0].name == "Build Agent Harness"
    assert manager.tasks[0].completed is False

def test_complete_task():
    manager = TaskManager()
    manager.add_task("Build Agent Harness")

    result = manager.complete_task(1)

    assert result is True
    assert manager.tasks[0].completed is True

def test_complete_nonexistent_task():
    manager = TaskManager()
    result = manager.complete_task(99)
    assert result is False
