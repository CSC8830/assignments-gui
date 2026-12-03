import streamlit as st
import os
import json
import base64

st.set_page_config(page_title="Computer Vision Portfolio", layout="wide")
st.title("Computer Vision Assignments")

base_dir = "."
folders = sorted([
    f for f in os.listdir(base_dir) 
    if os.path.isdir(f) and not f.startswith(".")
])

selected_folder = st.sidebar.selectbox("Select an Assignment:", folders)
st.header(f"📁 {selected_folder.replace('_', ' ')}")

folder_path = os.path.join(base_dir, selected_folder)

# Walk through the folder AND all nested subfolders
found_files = []
for root, dirs, files in os.walk(folder_path):
    # Ignore hidden folders like .ipynb_checkpoints
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for file in sorted(files):
        if not file.startswith("."):
            found_files.append(os.path.join(root, file))

if not found_files:
    st.info("No files found in this folder.")
else:
    for file_path in found_files:
        rel_path = os.path.relpath(file_path, folder_path)
        ext = os.path.splitext(file_path)[1].lower()

        # 1. Images
        if ext in (".png", ".jpg", ".jpeg", ".gif", ".bmp"):
            st.subheader(f"🖼️ {rel_path}")
            st.image(file_path, use_container_width=True)

        # 2. Videos
        elif ext in (".mp4", ".mov", ".webm"):
            st.subheader(f"🎥 {rel_path}")
            st.video(file_path)

        # 3. Python Scripts
        elif ext == ".py":
            with st.expander(f"🐍 Code: {rel_path}"):
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    st.code(f.read(), language="python")

        # 4. Jupyter Notebooks (.ipynb)
        elif ext == ".ipynb":
            with st.expander(f"📓 Notebook: {rel_path}"):
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    nb = json.load(f)
                for cell in nb.get("cells", []):
                    source = "".join(cell.get("source", []))
                    if cell.get("cell_type") == "markdown":
                        st.markdown(source)
                    elif cell.get("cell_type") == "code":
                        st.code(source, language="python")

        # 5. Markdown / Text
        elif ext in (".md", ".txt"):
            st.subheader(f"📝 {rel_path}")
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                st.markdown(f.read())

        # 6. PDF Reports
        elif ext == ".pdf":
            with st.expander(f"📄 PDF Document: {rel_path}"):
                with open(file_path, "rb") as f:
                    base64_pdf = base64.b64encode(f.read()).decode("utf-8")
                pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
                st.markdown(pdf_display, unsafe_allow_html=True)

        # 7. Any other file (Word docs, CSVs, etc.) -> Download button
        else:
            with open(file_path, "rb") as f:
                st.download_button(
                    label=f"⬇️ Download {rel_path}",
                    data=f,
                    file_name=os.path.basename(file_path),
                    key=file_path
                )
