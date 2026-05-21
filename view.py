import streamlit as st
import controller

@st.dialog("Редагування справи")
def edit_task_dialog(task):
    st.write(f"Ви редагуєте справу №{task['id']}")
    edited_text = st.text_input("Новий опис справи:", value=task['title'], key="editing_task_text")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Зберегти", use_container_width=True):
            if edited_text.strip():
                success, msg = controller.update_task(task['id'], edited_text)
                if success:
                    st.session_state.editing = None
                    st.rerun()
                else:
                    st.error(msg)
            else:
                st.error("Порожній текст!")
    with col2:
        if st.button("Скасувати", use_container_width=True):
            st.session_state.editing = None
            st.rerun()

@st.dialog("Знищення доказу")
def delete_task_dialog(task):
    st.warning(f"Ви впевнені, що хочете остаточно видалити справу №{task['id']}?")
    st.write(f"**{task['title']}**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔥 Так, видалити", use_container_width=True):
            success, msg = controller.delete_task(task['id'])
            if success:
                st.session_state.deleting = None
                st.rerun()
            else:
                st.error(msg)
    with col2:
        if st.button("Скасувати", use_container_width=True):
            st.session_state.deleting = None
            st.rerun()

def render_app():
    st.set_page_config(page_title="Detective Tasks", page_icon="🕵️", layout="centered")
    st.title("🕵️ Detective Tasks")
    if st.session_state.get("show_balloons", False):
        st.balloons()
        st.session_state.show_balloons = False
    if "editing" not in st.session_state:
        st.session_state.editing = None
    if "deleting" not in st.session_state:
        st.session_state.deleting = None
    if "search_q" not in st.session_state:
        st.session_state.search_q = ""
    if "filter_status" not in st.session_state:
        st.session_state.filter_status = "Всі"
    
    tasks = controller.get_all_tasks()
    total_tasks = len(tasks)
    done_tasks = len([t for t in tasks if t.get("done", False)])
    
    col1, col2 = st.columns(2)
    col1.metric("Всього справ", total_tasks)
    col2.metric("Закрито", done_tasks)
    
    if total_tasks > 0:
        st.progress(done_tasks / total_tasks)
    
    st.divider()

   
    with st.form("add_form", clear_on_submit=True):
        new_task = st.text_input("Що потрібно зробити:")
        c1, c2 = st.columns(2)
        with c1:
            deadline = st.text_input("Термін (необов'язково):", placeholder="ДД.ММ.РРРР ГГ:ХХ")
        with c2:
            priority = st.selectbox("Пріоритет:", ["Високий", "Середній", "Низький"], index=1)
            
        if st.form_submit_button("Додати у справу", type="primary", use_container_width=True):
            success, message = controller.add_new_task(new_task, deadline, priority)
            if success:
                st.toast(message, icon="✅")
                st.rerun()
            else:
                st.error(message)

    st.divider()

    c_search, c_filter = st.columns([3, 1])
    with c_search:
        st.text_input("🔍 Пошук", placeholder="Знайти доказ...", key="search_q")
    with c_filter:
        st.selectbox("Фільтр", ["Всі", "Активні", "Закриті"], key="filter_status")

    filtered_tasks = tasks
    if st.session_state.search_q:
        filtered_tasks = [t for t in filtered_tasks if st.session_state.search_q.lower() in t.get("title", "").lower()]
    if st.session_state.filter_status == "Активні":
        filtered_tasks = [t for t in filtered_tasks if not t.get("done")]
    elif st.session_state.filter_status == "Закриті":
        filtered_tasks = [t for t in filtered_tasks if t.get("done")]

    priority_map = {"Високий": 1, "Середній": 2, "Низький": 3}
    filtered_tasks.sort(key=lambda x: (x.get("done", False), priority_map.get(x.get("priority", "Середній"), 2)))

    if not filtered_tasks:
        st.info("Нічого не знайдено.")
    else:
        for task in filtered_tasks:
            idx = task["id"]
            title = task["title"]
            is_done = task.get("done", False)
            task_deadline = task.get("deadline")
            pri_val = task.get("priority", "Середній")
            
            p_color = {"Високий": "🔴", "Середній": "🟡", "Низький": "🟢"}.get(pri_val, "⚪")
            
            c1, c2, c3, c4 = st.columns([5, 1, 1, 1])
            
            with c1:
                display_text = f"{p_color} **{idx}.** {title}"
                if is_done:
                    st.write(f"~~{display_text}~~")
                else:
                    st.write(display_text)
                    if task_deadline:
                        if controller.check_overdue(task_deadline):
                            st.caption(f"🚨 Прострочено: {task_deadline}")
                        else:
                            st.caption(f"📅 Дедлайн: {task_deadline}")
            
            with c2:
                if not is_done:
                    if st.button("✅", key=f"done_{idx}"):
                        success, msg = controller.finish_task(idx)
                        if success:
                            st.session_state.show_balloons = True 
                            st.toast(msg, icon="🎯")
                            st.rerun()
            
            with c3:
                if not is_done:
                    if st.button("✏️", key=f"edit_btn_{idx}"):
                        st.session_state.editing = idx
                        st.rerun()
                        
            with c4:
                if st.button("🗑️", key=f"del_{idx}"):
                    st.session_state.deleting = idx
                    st.rerun()

    if st.session_state.editing is not None:
        current_task = next((t for t in tasks if t["id"] == st.session_state.editing), None)
        if current_task:
            edit_task_dialog(current_task)

    if st.session_state.deleting is not None:
        current_task = next((t for t in tasks if t["id"] == st.session_state.deleting), None)
        if current_task:
            delete_task_dialog(current_task)

    
