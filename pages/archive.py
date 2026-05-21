import streamlit as st
import controller
import os

def render_archive_page():
    st.title("🗄️ Архівні копії бази")

    try:
        archives = controller.get_archives()
    except AttributeError:
        archives = [f for f in os.listdir() if f.endswith('.zip') or f.endswith('.json')]

    if not archives:
        st.info("Архівів поки немає.")
    else:
        for arc in archives:
            name = os.path.basename(arc)
            c1, c2 = st.columns([3, 1])
            
            with c1:
                with open(arc, "rb") as f:
                    data = f.read()
                st.download_button(
                    label=f"📥 Завантажити {name}",
                    data=data,
                    file_name=name,
                    mime="application/zip" if name.endswith('.zip') else "application/json",
                    key=f"dl_{name}",
                    use_container_width=True
                )
            
            with c2:
                if st.button("⏪ Відновити", key=f"res_{name}", use_container_width=True):
                    success, msg = controller.restore_archive_data(arc)
                    if success:
                        st.success(msg)
                    else:
                        st.error(msg)

    st.divider()
    st.subheader("Керування системою")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🧨 Очистити базу", use_container_width=True):
            success, msg = controller.clear_all_tasks()
            if success:
                st.toast(msg, icon="🗑️")
                st.rerun()
                
    with col2:
        if st.button("📦 Створити Backup", use_container_width=True):
            success, msg = controller.backup_tasks()
            if success:
                st.toast(f"Збережено: {msg}", icon="📦")
                st.rerun()
            else:
                st.error(msg)
                
    with col3:
        archive_name = st.text_input("Назва нового архіву", value="archive", label_visibility="collapsed")
        if st.button("🗜️ Створити Archive", use_container_width=True):
            success, msg = controller.archive_tasks(archive_name)
            if success:
                st.toast(f"Архів: {msg}", icon="🗜️")
                st.rerun()
            else:
                st.error(msg)