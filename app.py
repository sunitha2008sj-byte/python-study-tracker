import streamlit as st

st.set_page_config(page_title="Study Task Tracker", page_icon="📚")
st.title("📚 Study Task Tracker")
st.caption("Built in Python with Streamlit — add your tasks and check them off.")

if "tasks" not in st.session_state:
    st.session_state.tasks = [
        {"title": "Revise Unit 4 pointers", "done": False},
        {"title": "Practice 2 multiple integral problems", "done": False},
    ]

with st.form("add_task_form", clear_on_submit=True):
    new_task = st.text_input("New task", placeholder="e.g., Read Chapter 3 notes")
    submitted = st.form_submit_button("Add Task")
    if submitted and new_task.strip():
        st.session_state.tasks.append({"title": new_task.strip(), "done": False})
        st.rerun()

st.divider()

if not st.session_state.tasks:
    st.info("No tasks yet. Add one above!")
else:
    for i, task in enumerate(st.session_state.tasks):
        checked = st.checkbox(task["title"], value=task["done"], key=f"task_{i}")
        st.session_state.tasks[i]["done"] = checked

    st.divider()
    if st.button("Clear Completed Tasks"):
        st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
        st.rerun()
