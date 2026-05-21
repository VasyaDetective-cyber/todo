import streamlit as st
from core import get_todos, add_todo_core, complete_todo_core, edit_todo_core, delete_todo_core, clear_todos, backup_todos_core, make_archive_core, is_overdue, get_archive_files_core

def get_all_tasks():
    return get_todos()

def add_new_task(text, deadline, priority):
    if text.strip():
        try:
            d_val = deadline.strip() if deadline.strip() else None
            add_todo_core(text, d_val, priority)
            return True, "Успішно додано!"
        except ValueError as e:
            return False, str(e)
    return False, "Назва не може бути порожньою"

def finish_task(index):
    try:
        complete_todo_core(index)
        return True, "Готово!"
    except IndexError:
        return False, "Завдання не знайдено"

def update_task(index, new_text):
    if not new_text.strip():
        return False, "Порожній текст!"
    try:
        edit_todo_core(index, new_text)
        return True, "Оновлено!"
    except IndexError:
        return False, "Завдання не знайдено"

def delete_task(index):
    try:
        delete_todo_core(index)
        return True, "Видалено!"
    except Exception:
        return False, "Помилка видалення"

def clear_all_tasks():
    try:
        clear_todos()
        return True, "Список очищено!"
    except Exception:
        return False, "Помилка очищення"

def backup_tasks():
    try:
        path = backup_todos_core()
        return True, path
    except Exception:
        return False, "Помилка створення бекапу"

def archive_tasks(name):
    if not name.strip():
        name = "archive"
    try:
        path = make_archive_core(name.strip())
        return True, path
    except Exception:
        return False, "Помилка архівації"

def check_overdue(deadline):
    return is_overdue(deadline)

def get_archives():
    return get_archive_files_core()

def restore_archive_data(path):
    try:
        from core import restore_todos
        restore_todos(path)
        return True, "Базу успішно відновлено!"
    except Exception as e:
        return False, f"Помилка відновлення: {e}"