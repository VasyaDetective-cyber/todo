import streamlit as st
from view import render_app 
from pages.archive import render_archive_page
from pages.stats import render_stats_page

def main():
    st.sidebar.image("image.png", use_container_width=True)
    st.sidebar.markdown("---") 
    
    
    todos_page = st.Page(render_app, title="Справи", icon="📋", default=True)
    stats_page = st.Page(render_stats_page, title="Аналітика", icon="📊")
    archive_page = st.Page(render_archive_page, title="Архів", icon="📦")
    
    pg = st.navigation([todos_page, stats_page, archive_page])
    pg.run()

if __name__ == "__main__":
    main()