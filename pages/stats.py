import streamlit as st
import controller
import pandas as pd

def render_stats_page():
    st.title("📊 Аналітичний дашборд")

    tasks = controller.get_all_tasks()

    if not tasks:
        st.info("Немає даних для аналізу.")
        return

    df = pd.DataFrame(tasks)
    
    total = len(df)
    done = len(df[df['done'] == True])
    pending = total - done

    c1, c2, c3 = st.columns(3)
    c1.metric("Всього справ", total)
    c2.metric("Відкрито", pending, delta=f"-{done} закрито", delta_color="inverse")
    c3.metric("Виконано", done, delta=f"+{done} успішно", delta_color="normal")

    st.divider()

    st.subheader("Розподіл за статусом")
    chart_data = pd.DataFrame({
        "Статус": ["Відкрито", "Закрито"],
        "Кількість": [pending, done]
    }).set_index("Статус")
    
    st.bar_chart(chart_data, color=["#FF4B4B"])

    st.divider()

    st.subheader("Розподіл справ за рівнем загрози")
    priorities = {"Високий": 0, "Середній": 0, "Низький": 0}
    for task in tasks:
        p = task.get("priority", "Середній")
        if p in priorities:
            priorities[p] += 1
    st.bar_chart(priorities)

    st.divider()

    st.subheader("Дані та Експорт")
    col_dl, col_json = st.columns(2)
    
    with col_dl:
        st.download_button(
            label="📥 Експорт датасету (CSV)",
            data=df.to_csv(index=False).encode('utf-8'),
            file_name='detective_tasks.csv',
            mime='text/csv',
            use_container_width=True
        )
        
    with col_json:
        with st.expander("Подивитись сирі дані бази (JSON)"):
            st.json(tasks)