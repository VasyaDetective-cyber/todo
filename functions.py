import json
import os

DB_DIR = "data"
DB_NAME = "tasks.json"
DB_PATH = os.path.join(DB_DIR, DB_NAME)

def get_tasks():
    if not os.path.exists(DB_PATH):
        return []
    
    try:
        with open(DB_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                print("Помилка: некоректна структура файлу")
                return []
            return data
    except (json.JSONDecodeError, OSError):
        bak_path = DB_PATH + ".bak"
        try:
            os.replace(DB_PATH, bak_path)
            print(f"Попередження: файл пошкоджено. Створено бекап: {bak_path}")
        except OSError:
            print("Помилка: файл пошкоджено, бекап неможливий")
        return []

def write_tasks(tasks):
    os.makedirs(DB_DIR, exist_ok=True)
    tmp_path = DB_PATH + ".tmp"
    
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, DB_PATH)
    except OSError:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        print("Системна помилка: не вдалося зберегти дані")