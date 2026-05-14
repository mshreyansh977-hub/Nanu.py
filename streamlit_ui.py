import streamlit as st
from pathlib import Path
import os

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="File Manager",
    page_icon="🗂️",
    layout="wide",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Syne', sans-serif;
    }

    .stApp {
        background: #0d0f14;
        color: #e8eaf0;
    }

    h1, h2, h3 {
        font-family: 'Syne', sans-serif !important;
        font-weight: 800;
    }

    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #64ffda, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        color: #6b7280;
        font-size: 0.95rem;
        font-family: 'JetBrains Mono', monospace;
        margin-bottom: 2rem;
    }

    .card {
        background: #161b27;
        border: 1px solid #1f2937;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
    }

    .file-item {
        background: #0d1117;
        border: 1px solid #21262d;
        border-radius: 8px;
        padding: 0.5rem 0.9rem;
        margin: 0.25rem 0;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        color: #8b949e;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .success-box {
        background: #0d2818;
        border: 1px solid #238636;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        color: #3fb950;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
    }

    .error-box {
        background: #2d0f0f;
        border: 1px solid #6e1c1c;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        color: #f85149;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
    }

    .info-box {
        background: #0d1f3c;
        border: 1px solid #1f4488;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        color: #58a6ff;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
    }

    .stTextInput > div > div > input {
        background: #0d1117 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
        color: #e8eaf0 !important;
        font-family: 'JetBrains Mono', monospace !important;
    }

    .stTextArea > div > div > textarea {
        background: #0d1117 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
        color: #e8eaf0 !important;
        font-family: 'JetBrains Mono', monospace !important;
    }

    .stSelectbox > div > div {
        background: #0d1117 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
        color: #e8eaf0 !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #64ffda22, #a78bfa22) !important;
        border: 1px solid #64ffda55 !important;
        border-radius: 8px !important;
        color: #64ffda !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 700 !important;
        transition: all 0.2s !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #64ffda44, #a78bfa44) !important;
        border-color: #64ffda !important;
        transform: translateY(-1px);
    }

    [data-testid="stSidebar"] {
        background: #0d1117 !important;
        border-right: 1px solid #1f2937 !important;
    }

    .section-header {
        font-size: 1rem;
        font-weight: 700;
        color: #a78bfa;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid #1f2937;
    }

    .badge {
        display: inline-block;
        background: #1f2937;
        border-radius: 4px;
        padding: 0.15rem 0.5rem;
        font-size: 0.72rem;
        font-family: 'JetBrains Mono', monospace;
        color: #6b7280;
    }

    .badge-file { color: #64ffda; border: 1px solid #64ffda33; }
    .badge-folder { color: #fbbf24; border: 1px solid #fbbf2433; }
</style>
""", unsafe_allow_html=True)


# ─── Helpers ───────────────────────────────────────────────────────────────────
def get_all_items():
    p = Path('.')
    return list(p.rglob('*'))


def render_file_tree():
    items = get_all_items()
    if not items:
        st.markdown('<div class="info-box">📭 No files or folders found in current directory.</div>', unsafe_allow_html=True)
        return
    for i, item in enumerate(items):
        icon = "📁" if item.is_dir() else "📄"
        badge_class = "badge-folder" if item.is_dir() else "badge-file"
        label = "DIR" if item.is_dir() else item.suffix.upper().lstrip('.') or "FILE"
        st.markdown(
            f'<div class="file-item">{icon} {item} '
            f'<span class="badge {badge_class}">{label}</span></div>',
            unsafe_allow_html=True
        )


# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="main-title" style="font-size:1.5rem">🗂️ FileOps</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">CRUD · v1.0</div>', unsafe_allow_html=True)

    operation = st.selectbox(
        "Operation",
        [
            "📄 Create File",
            "👁️ Read File",
            "✏️ Update File",
            "🗑️ Delete File",
            "✏️ Rename File",
            "📁 Create Folder",
            "🗑️ Delete Folder",
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown('<div class="section-header">📂 Explorer</div>', unsafe_allow_html=True)
    render_file_tree()


# ─── Main Content ──────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">File Manager</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">// CRUD Operations · Python · pathlib</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 2], gap="large")

with col1:
    st.markdown(f'<div class="section-header">{operation}</div>', unsafe_allow_html=True)

    # ── CREATE FILE ─────────────────────────────────────────────────────────
    if operation == "📄 Create File":
        file_name = st.text_input("File name", placeholder="e.g. notes.txt")
        content = st.text_area("File content", placeholder="Write your content here...", height=160)
        if st.button("Create File", use_container_width=True):
            if not file_name:
                st.markdown('<div class="error-box">⚠️ Please enter a file name.</div>', unsafe_allow_html=True)
            else:
                p = Path(file_name)
                if p.exists():
                    st.markdown('<div class="error-box">❌ File already exists!</div>', unsafe_allow_html=True)
                else:
                    try:
                        with open(file_name, 'w') as f:
                            f.write(content)
                        st.markdown('<div class="success-box">✅ File created successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)

    # ── READ FILE ───────────────────────────────────────────────────────────
    elif operation == "👁️ Read File":
        file_name = st.text_input("File name", placeholder="e.g. notes.txt")
        if st.button("Read File", use_container_width=True):
            if not file_name:
                st.markdown('<div class="error-box">⚠️ Please enter a file name.</div>', unsafe_allow_html=True)
            else:
                p = Path(file_name)
                if p.exists():
                    try:
                        with open(file_name, 'r') as f:
                            file_content = f.read()
                        st.markdown('<div class="success-box">✅ File read successfully!</div>', unsafe_allow_html=True)
                        st.code(file_content, language="text")
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ File not found!</div>', unsafe_allow_html=True)

    # ── UPDATE FILE ─────────────────────────────────────────────────────────
    elif operation == "✏️ Update File":
        file_name = st.text_input("File name", placeholder="e.g. notes.txt")
        mode = st.radio("Update mode", ["Overwrite", "Append"], horizontal=True)
        new_content = st.text_area("New content", placeholder="Enter content...", height=140)
        if st.button("Update File", use_container_width=True):
            if not file_name:
                st.markdown('<div class="error-box">⚠️ Please enter a file name.</div>', unsafe_allow_html=True)
            else:
                p = Path(file_name)
                if p.exists():
                    try:
                        write_mode = 'w' if mode == "Overwrite" else 'a'
                        with open(file_name, write_mode) as f:
                            f.write(new_content)
                        st.markdown(f'<div class="success-box">✅ File {mode.lower()}d successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ File does not exist!</div>', unsafe_allow_html=True)

    # ── DELETE FILE ─────────────────────────────────────────────────────────
    elif operation == "🗑️ Delete File":
        file_name = st.text_input("File name", placeholder="e.g. notes.txt")
        confirm = st.checkbox("I confirm I want to permanently delete this file")
        if st.button("Delete File", use_container_width=True):
            if not file_name:
                st.markdown('<div class="error-box">⚠️ Please enter a file name.</div>', unsafe_allow_html=True)
            elif not confirm:
                st.markdown('<div class="info-box">ℹ️ Please confirm deletion by checking the box.</div>', unsafe_allow_html=True)
            else:
                p = Path(file_name)
                if p.exists():
                    try:
                        os.remove(p)
                        st.markdown('<div class="success-box">✅ File deleted successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ File does not exist!</div>', unsafe_allow_html=True)

    # ── RENAME FILE ─────────────────────────────────────────────────────────
    elif operation == "✏️ Rename File":
        file_name = st.text_input("Current file name", placeholder="e.g. old_name.txt")
        new_name = st.text_input("New file name", placeholder="e.g. new_name.txt")
        if st.button("Rename File", use_container_width=True):
            if not file_name or not new_name:
                st.markdown('<div class="error-box">⚠️ Please fill both fields.</div>', unsafe_allow_html=True)
            else:
                p = Path(file_name)
                if p.exists():
                    try:
                        p.rename(new_name)
                        st.markdown('<div class="success-box">✅ File renamed successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ File not found!</div>', unsafe_allow_html=True)

    # ── CREATE FOLDER ───────────────────────────────────────────────────────
    elif operation == "📁 Create Folder":
        folder_name = st.text_input("Folder name", placeholder="e.g. my_folder")
        if st.button("Create Folder", use_container_width=True):
            if not folder_name:
                st.markdown('<div class="error-box">⚠️ Please enter a folder name.</div>', unsafe_allow_html=True)
            else:
                p = Path(folder_name)
                if p.exists():
                    st.markdown('<div class="error-box">❌ Folder already exists!</div>', unsafe_allow_html=True)
                else:
                    try:
                        p.mkdir()
                        st.markdown('<div class="success-box">✅ Folder created successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)

    # ── DELETE FOLDER ───────────────────────────────────────────────────────
    elif operation == "🗑️ Delete Folder":
        folder_name = st.text_input("Folder name", placeholder="e.g. my_folder")
        confirm = st.checkbox("I confirm I want to permanently delete this folder")
        if st.button("Delete Folder", use_container_width=True):
            if not folder_name:
                st.markdown('<div class="error-box">⚠️ Please enter a folder name.</div>', unsafe_allow_html=True)
            elif not confirm:
                st.markdown('<div class="info-box">ℹ️ Please confirm deletion by checking the box.</div>', unsafe_allow_html=True)
            else:
                p = Path(folder_name)
                if p.exists():
                    try:
                        p.rmdir()
                        st.markdown('<div class="success-box">✅ Folder deleted successfully!</div>', unsafe_allow_html=True)
                        st.rerun()
                    except Exception as e:
                        st.markdown(f'<div class="error-box">❌ Error: {e}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ Folder not found!</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-header">📊 Stats</div>', unsafe_allow_html=True)
    items = get_all_items()
    files = [i for i in items if i.is_file()]
    folders = [i for i in items if i.is_dir()]

    c1, c2 = st.columns(2)
    with c1:
        st.metric("📄 Files", len(files))
    with c2:
        st.metric("📁 Folders", len(folders))

    st.markdown('<div class="section-header" style="margin-top:1.5rem">📌 Tips</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card" style="font-size:0.83rem; color:#6b7280; font-family:'JetBrains Mono',monospace; line-height:1.8">
    • Use <span style="color:#64ffda">relative paths</span> from working dir<br>
    • Folders must be <span style="color:#64ffda">empty</span> to delete<br>
    • Append mode <span style="color:#64ffda">preserves</span> existing content<br>
    • Rename also works for <span style="color:#64ffda">moving</span> files
    </div>
    """, unsafe_allow_html=True)




