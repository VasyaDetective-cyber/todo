import functions
import time
import shutil
import os
from datetime import datetime
import pathlib
import zipfile

DATE_FORMAT = "%d.%m.%Y %H:%M"

def get_source_file():
    return functions.DB_PATH

def clear_todos():
    functions.write_tasks([])

def get_todos():
    return functions.get_tasks()

def count_todos():
    return len(functions.get_tasks())

def is_overdue(deadline_str):
    if not deadline_str:
        return False
    try:
        dt = datetime.strptime(deadline_str, DATE_FORMAT)
        return datetime.now() > dt
    except ValueError:
        return False

def add_todo_core(title, deadline=None, priority="Середній"):
    if deadline:
        try:
            datetime.strptime(deadline, DATE_FORMAT)
        except ValueError:
            raise ValueError(f"Формат: {DATE_FORMAT}")
    tasks = functions.get_tasks()
    new_id = max((t.get("id", 0) for t in tasks), default=0) + 1
    tasks.append({
        "id": new_id,
        "title": title.strip(),
        "done": False,
        "created": datetime.now().strftime(DATE_FORMAT),
        "deadline": deadline,
        "priority": priority
    })
    functions.write_tasks(tasks)
    return True

def edit_todo_core(num, new_title):
    tasks = functions.get_tasks()
    for t in tasks:
        if t["id"] == num:
            t["title"] = new_title
            functions.write_tasks(tasks)
            return True
    raise IndexError

def complete_todo_core(num):
    tasks = functions.get_tasks()
    for t in tasks:
        if t["id"] == num:
            t["done"] = True
            t["completed_at"] = datetime.now().strftime(DATE_FORMAT)
            functions.write_tasks(tasks)
            return t["title"]
    raise IndexError

def delete_todo_core(task_id: int):
    tasks = functions.get_tasks()
    updated_tasks = [t for t in tasks if t['id'] != task_id]
    functions.write_tasks(updated_tasks)

def backup_todos_core():
    source = get_source_file()
    dest_path = source + ".bak"
    shutil.copy(source, dest_path)
    return dest_path

def make_archive_core(name):
    source = get_source_file()
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    dest_dir = pathlib.Path("data")
    dest_dir.mkdir(exist_ok=True)
    dest_path = dest_dir / f"{name}-{timestamp}.zip"
    
    with zipfile.ZipFile(dest_path, 'w') as archive:
        archive.write(source, arcname=pathlib.Path(source).name)
    return str(dest_path)

def get_archive_files_core():
    dest_dir = pathlib.Path("data")
    if not dest_dir.exists():
        return []
    return sorted([str(p) for p in dest_dir.glob("*.zip")], reverse=True)

def restore_todos(archive_path):
    import shutil
    if archive_path.endswith('.zip'):
        shutil.unpack_archive(archive_path, '.')
    else:
        raise ValueError("Формат не підтримується")