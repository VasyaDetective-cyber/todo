import streamlit as st
import controller

def render_todos_page():
    st.title("🕵️ Detective Tasks")
    
    tasks = controller.get_all_tasks()
    total = len(tasks)
    done = len([t for t in tasks if t.get("done", False)])
    
    col1, col2 = st.columns(2)
    col1.metric("Всього справ", total)
    col2.metric("Закрито", done)
    
    if total > 0:
        st.progress(done / total)
    
    st.divider()

    c_search, c_filter = st.columns([3, 1])
    with c_search:
        st.text_input("🔍 Пошук", key="search_q")
    with c_filter:
        st.selectbox("Фільтр", ["Всі", "Активні", "Закриті"], key="filter_status")

    filtered = tasks
    if st.session_state.get("search_q"):
        q = st.session_state.search_q.lower()
        filtered = [t for t in filtered if q in t.get("title", "").lower()]
    
    status = st.session_state.get("filter_status")
    if status == "Активні":
        filtered = [t for t in filtered if not t.get("done")]
    elif status == "Закриті":
        filtered = [t for t in filtered if t.get("done")]

    if not filtered:
        st.info("Нічого не знайдено.")
    else:
        for task in filtered:
            idx = task["id"]
            is_done = task.get("done", False)
            p_color = {"Високий": "🔴", "Середній": "🟡", "Низький": "🟢"}.get(task.get("priority"), "⚪")
            
            c1, c2, c3, c4 = st.columns([5, 1, 1, 1])
            with c1:
                txt = f"{p_color} **{idx}.** {task['title']}"
                st.write(f"~~{txt}~~" if is_done else txt)
            
            with c2:
                if not is_done and st.button("✅", key=f"done_{idx}"):
                    controller.finish_task(idx)
                    st.rerun()
            with c3:
                if not is_done:
                    with st.popover("✏️"):
                        new_val = st.text_input("Змінити:", value=task['title'], key=f"ed_{idx}")
                        if st.button("Зберегти", key=f"sv_{idx}"):
                            controller.update_task(idx, new_val)
                            st.rerun()
            with c4:
                if st.button("🗑️", key=f"del_{idx}"):
                    controller.delete_task(idx)
                    st.rerun()