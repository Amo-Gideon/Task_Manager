from task_manager.storage import save_tasks, load_tasks
from task_manager.task import Task
import json

def test_save_and_load_tasks(tmp_path):
    tasks = [
        Task(1, "Study Python"),
        Task(2, "Build Agent Harness")
    ]
    filename = tmp_path / "tasks.json"
    save_tasks(tasks, filename)
    data = load_tasks(filename)
    assert len(data) == 2
    assert data[0].name == "Study Python"
    assert data[1].name == "Build Agent Harness"

def test_save_load_task(tmp_path):
    task = Task(
        1,"Build Multimodal Qant", 
    )
    task.mark_completed()
    filename = tmp_path / "tasks2.json"
    save_tasks([task], filename)
    data = load_tasks(filename)
    assert len(data) == 1
    assert data[0].task_id == 1
    assert data[0].completed is True



def test_load_invalid_task_record(tmp_path):
    filename = tmp_path / "invalid.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(["Study Python", "Build Agent Harness"],file)
    data = load_tasks(filename)
    assert data == []


def test_load_task_with_missing_fields(tmp_path):
    filename = tmp_path /"inavlid.json"
    with open(filename, "w", encoding="utf-8") as file:
        json.dump([{"task_id": 1, "name":"Learn Python"}], file)
    
    data =load_tasks(filename)
    assert data == []


def test_load_task_with_invalid_types(tmp_path):
    filename = tmp_path/"invalid_json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump([{"task_id":"1","name": "Programming","completed": False}], file)
    

    data = load_tasks(filename)

    assert data == []