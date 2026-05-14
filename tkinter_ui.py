import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
import os

# ─── Theme Constants ───────────────────────────────────────────────────────────
BG_DARK    = "#0d0f14"
BG_CARD    = "#161b27"
BG_INPUT   = "#0d1117"
BORDER     = "#1f2937"
ACCENT     = "#64ffda"
ACCENT2    = "#a78bfa"
TEXT_MAIN  = "#e8eaf0"
TEXT_MUTED = "#6b7280"
SUCCESS    = "#3fb950"
ERROR      = "#f85149"
INFO       = "#58a6ff"
WARNING    = "#fbbf24"


# ─── Helpers ───────────────────────────────────────────────────────────────────
def get_all_items():
    p = Path('.')
    return list(p.rglob('*'))


# ─── Main Application ──────────────────────────────────────────────────────────
class FileManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🗂️  FileOps — CRUD Manager")
        self.root.geometry("1000x680")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(True, True)

        self._setup_styles()
        self._build_layout()
        self.show_operation("create_file")

    # ── Styles ─────────────────────────────────────────────────────────────────
    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("Dark.TFrame", background=BG_DARK)
        style.configure("Card.TFrame", background=BG_CARD)

        style.configure("Sidebar.TButton",
            background=BG_CARD, foreground=TEXT_MUTED,
            borderwidth=0, focuscolor='none',
            font=("Courier", 10), anchor="w", padding=(12, 8)
        )
        style.map("Sidebar.TButton",
            background=[("active", "#1f2d3d"), ("pressed", "#1f2d3d")],
            foreground=[("active", ACCENT)]
        )
        style.configure("Active.TButton",
            background="#0d1f2d", foreground=ACCENT,
            borderwidth=0, focuscolor='none',
            font=("Courier", 10, "bold"), anchor="w", padding=(12, 8)
        )
        style.configure("Action.TButton",
            background=BG_INPUT, foreground=ACCENT,
            borderwidth=1, relief="solid", focuscolor='none',
            font=("Courier", 10, "bold"), padding=(10, 8)
        )
        style.map("Action.TButton",
            background=[("active", "#0d1f2d")],
        )
        style.configure("Treeview",
            background=BG_INPUT, fieldbackground=BG_INPUT,
            foreground=TEXT_MUTED, rowheight=24,
            font=("Courier", 9), borderwidth=0
        )
        style.configure("Treeview.Heading",
            background=BG_CARD, foreground=TEXT_MUTED,
            font=("Courier", 9, "bold"), borderwidth=0
        )
        style.map("Treeview", background=[("selected", "#1f2d3d")], foreground=[("selected", ACCENT)])

    # ── Layout ─────────────────────────────────────────────────────────────────
    def _build_layout(self):
        # Root grid
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # ── Sidebar ────────────────────────────────────────────────────────────
        sidebar = tk.Frame(self.root, bg=BG_CARD, width=220, bd=0)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)
        sidebar.grid_rowconfigure(8, weight=1)

        # Logo
        logo_frame = tk.Frame(sidebar, bg=BG_CARD, pady=18)
        logo_frame.grid(row=0, column=0, sticky="ew", padx=0)
        tk.Label(logo_frame, text="🗂️  FileOps", bg=BG_CARD,
                 fg=ACCENT, font=("Courier", 15, "bold")).pack(anchor="w", padx=16)
        tk.Label(logo_frame, text="CRUD · v1.0", bg=BG_CARD,
                 fg=TEXT_MUTED, font=("Courier", 8)).pack(anchor="w", padx=16)

        # Separator
        tk.Frame(sidebar, bg=BORDER, height=1).grid(row=1, column=0, sticky="ew")

        # Section label
        tk.Label(sidebar, text="FILES", bg=BG_CARD, fg=TEXT_MUTED,
                 font=("Courier", 8), anchor="w").grid(row=2, column=0, sticky="ew", padx=16, pady=(12,4))

        self.nav_buttons = {}
        ops = [
            ("create_file",   "📄  Create File"),
            ("read_file",     "👁️  Read File"),
            ("update_file",   "✏️  Update File"),
            ("delete_file",   "🗑️  Delete File"),
            ("rename_file",   "🔤  Rename File"),
        ]
        for i, (key, label) in enumerate(ops):
            btn = ttk.Button(sidebar, text=label, style="Sidebar.TButton",
                             command=lambda k=key: self.show_operation(k))
            btn.grid(row=3+i, column=0, sticky="ew", padx=4, pady=1)
            self.nav_buttons[key] = btn

        tk.Label(sidebar, text="FOLDERS", bg=BG_CARD, fg=TEXT_MUTED,
                 font=("Courier", 8), anchor="w").grid(row=8, column=0, sticky="ew", padx=16, pady=(12,4))
        folder_ops = [
            ("create_folder", "📁  Create Folder"),
            ("delete_folder", "🗑️  Delete Folder"),
        ]
        for i, (key, label) in enumerate(folder_ops):
            btn = ttk.Button(sidebar, text=label, style="Sidebar.TButton",
                             command=lambda k=key: self.show_operation(k))
            btn.grid(row=9+i, column=0, sticky="ew", padx=4, pady=1)
            self.nav_buttons[key] = btn

        # Explorer at bottom of sidebar
        tk.Frame(sidebar, bg=BORDER, height=1).grid(row=11, column=0, sticky="ew")
        tk.Label(sidebar, text="EXPLORER", bg=BG_CARD, fg=TEXT_MUTED,
                 font=("Courier", 8), anchor="w").grid(row=12, column=0, sticky="ew", padx=16, pady=(10,4))

        explorer_frame = tk.Frame(sidebar, bg=BG_INPUT)
        explorer_frame.grid(row=13, column=0, sticky="nsew", padx=8, pady=(0,8))
        sidebar.grid_rowconfigure(13, weight=1)

        self.tree = ttk.Treeview(explorer_frame, show="tree", selectmode="browse")
        scrollbar = ttk.Scrollbar(explorer_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.refresh_tree()

        # ── Main Panel ─────────────────────────────────────────────────────────
        main_frame = tk.Frame(self.root, bg=BG_DARK)
        main_frame.grid(row=0, column=1, sticky="nsew", padx=0)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)

        # Header
        header = tk.Frame(main_frame, bg=BG_DARK, pady=20, padx=28)
        header.grid(row=0, column=0, sticky="ew")
        self.title_var = tk.StringVar(value="Create File")
        tk.Label(header, textvariable=self.title_var, bg=BG_DARK, fg=TEXT_MAIN,
                 font=("Courier", 20, "bold")).pack(anchor="w")
        tk.Label(header, text="// pathlib · os · Python CRUD", bg=BG_DARK,
                 fg=TEXT_MUTED, font=("Courier", 9)).pack(anchor="w")

        # Content area
        self.content_frame = tk.Frame(main_frame, bg=BG_DARK)
        self.content_frame.grid(row=1, column=0, sticky="nsew", padx=28, pady=(0,20))
        self.content_frame.grid_columnconfigure(0, weight=1)

        # Status bar
        status_bar = tk.Frame(main_frame, bg=BG_CARD, height=36, bd=0)
        status_bar.grid(row=2, column=0, sticky="ew")
        status_bar.grid_propagate(False)
        self.status_var = tk.StringVar(value="Ready.")
        self.status_color = tk.StringVar(value=TEXT_MUTED)
        self.status_label = tk.Label(status_bar, textvariable=self.status_var,
                                     bg=BG_CARD, fg=TEXT_MUTED,
                                     font=("Courier", 9), anchor="w", padx=16)
        self.status_label.pack(side="left", fill="both")

    # ── Tree Refresh ───────────────────────────────────────────────────────────
    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        items = get_all_items()
        for item in items:
            icon = "📁 " if item.is_dir() else "📄 "
            self.tree.insert("", "end", text=icon + str(item))

    # ── Status ─────────────────────────────────────────────────────────────────
    def set_status(self, msg, kind="info"):
        colors = {"success": SUCCESS, "error": ERROR, "info": INFO, "warn": WARNING}
        self.status_var.set(msg)
        self.status_label.config(fg=colors.get(kind, TEXT_MUTED))

    # ── Navigation ─────────────────────────────────────────────────────────────
    def show_operation(self, key):
        self.current_op = key

        # Update button styles
        for k, btn in self.nav_buttons.items():
            btn.configure(style="Active.TButton" if k == key else "Sidebar.TButton")

        titles = {
            "create_file": "Create File",
            "read_file": "Read File",
            "update_file": "Update File",
            "delete_file": "Delete File",
            "rename_file": "Rename File",
            "create_folder": "Create Folder",
            "delete_folder": "Delete Folder",
        }
        self.title_var.set(titles.get(key, key))

        for w in self.content_frame.winfo_children():
            w.destroy()

        builders = {
            "create_file":   self._build_create_file,
            "read_file":     self._build_read_file,
            "update_file":   self._build_update_file,
            "delete_file":   self._build_delete_file,
            "rename_file":   self._build_rename_file,
            "create_folder": self._build_create_folder,
            "delete_folder": self._build_delete_folder,
        }
        builders[key]()
        self.set_status(f"Operation: {titles[key]}", "info")

    # ── Widget Helpers ─────────────────────────────────────────────────────────
    def _label(self, parent, text):
        tk.Label(parent, text=text, bg=BG_DARK, fg=TEXT_MUTED,
                 font=("Courier", 9), anchor="w").pack(fill="x", pady=(10,2))

    def _entry(self, parent, placeholder=""):
        e = tk.Entry(parent, bg=BG_INPUT, fg=TEXT_MAIN, insertbackground=ACCENT,
                     relief="flat", font=("Courier", 11), bd=0,
                     highlightthickness=1, highlightbackground=BORDER,
                     highlightcolor=ACCENT)
        e.pack(fill="x", ipady=8)
        if placeholder:
            e.insert(0, placeholder)
            e.config(fg=TEXT_MUTED)
            def on_focus_in(ev, entry=e, ph=placeholder):
                if entry.get() == ph:
                    entry.delete(0, "end")
                    entry.config(fg=TEXT_MAIN)
            def on_focus_out(ev, entry=e, ph=placeholder):
                if not entry.get():
                    entry.insert(0, ph)
                    entry.config(fg=TEXT_MUTED)
            e.bind("<FocusIn>", on_focus_in)
            e.bind("<FocusOut>", on_focus_out)
        return e

    def _textarea(self, parent, height=8):
        ta = scrolledtext.ScrolledText(parent, bg=BG_INPUT, fg=TEXT_MAIN,
                                       insertbackground=ACCENT, relief="flat",
                                       font=("Courier", 10), height=height, bd=0,
                                       highlightthickness=1, highlightbackground=BORDER,
                                       highlightcolor=ACCENT)
        ta.pack(fill="x", pady=(0,4))
        return ta

    def _button(self, parent, text, command, color=ACCENT):
        btn = tk.Button(parent, text=text, command=command,
                        bg=BG_INPUT, fg=color, activebackground="#0d1f2d",
                        activeforeground=color, relief="flat",
                        font=("Courier", 10, "bold"), cursor="hand2",
                        bd=0, highlightthickness=1,
                        highlightbackground=color, pady=10)
        btn.pack(fill="x", pady=(12,0))
        return btn

    def _get_entry_val(self, entry, placeholder=""):
        val = entry.get()
        return "" if val == placeholder else val.strip()

    # ── Operations ─────────────────────────────────────────────────────────────
    def _build_create_file(self):
        f = self.content_frame
        self._label(f, "File name")
        self.cf_name = self._entry(f, "e.g. notes.txt")
        self._label(f, "Content")
        self.cf_content = self._textarea(f)
        self._button(f, "  ✦  Create File", self._do_create_file)

    def _do_create_file(self):
        name = self._get_entry_val(self.cf_name, "e.g. notes.txt")
        if not name:
            self.set_status("⚠ Please enter a file name.", "warn"); return
        p = Path(name)
        if p.exists():
            self.set_status("❌ File already exists!", "error"); return
        try:
            content = self.cf_content.get("1.0", "end-1c")
            with open(name, 'w') as f:
                f.write(content)
            self.set_status(f"✅ File '{name}' created successfully!", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_read_file(self):
        f = self.content_frame
        self._label(f, "File name")
        self.rf_name = self._entry(f, "e.g. notes.txt")
        self._button(f, "  👁  Read File", self._do_read_file)
        self._label(f, "File contents")
        self.rf_output = self._textarea(f, height=12)
        self.rf_output.config(state="disabled")

    def _do_read_file(self):
        name = self._get_entry_val(self.rf_name, "e.g. notes.txt")
        if not name:
            self.set_status("⚠ Please enter a file name.", "warn"); return
        p = Path(name)
        if not p.exists():
            self.set_status("❌ File not found!", "error"); return
        try:
            with open(name, 'r') as f:
                content = f.read()
            self.rf_output.config(state="normal")
            self.rf_output.delete("1.0", "end")
            self.rf_output.insert("1.0", content)
            self.rf_output.config(state="disabled")
            self.set_status(f"✅ File '{name}' read successfully!", "success")
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_update_file(self):
        f = self.content_frame
        self._label(f, "File name")
        self.uf_name = self._entry(f, "e.g. notes.txt")
        self._label(f, "Mode")
        self.uf_mode = tk.StringVar(value="overwrite")
        mode_frame = tk.Frame(f, bg=BG_DARK)
        mode_frame.pack(fill="x", pady=(0,4))
        for val, lbl in [("overwrite","Overwrite"), ("append","Append")]:
            tk.Radiobutton(mode_frame, text=lbl, variable=self.uf_mode, value=val,
                           bg=BG_DARK, fg=TEXT_MUTED, activebackground=BG_DARK,
                           selectcolor=BG_INPUT, font=("Courier", 10),
                           activeforeground=ACCENT).pack(side="left", padx=(0,16))
        self._label(f, "New content")
        self.uf_content = self._textarea(f)
        self._button(f, "  ✏  Update File", self._do_update_file, WARNING)

    def _do_update_file(self):
        name = self._get_entry_val(self.uf_name, "e.g. notes.txt")
        if not name:
            self.set_status("⚠ Please enter a file name.", "warn"); return
        p = Path(name)
        if not p.exists():
            self.set_status("❌ File does not exist!", "error"); return
        try:
            mode = 'w' if self.uf_mode.get() == "overwrite" else 'a'
            content = self.uf_content.get("1.0", "end-1c")
            with open(name, mode) as f:
                f.write(content)
            self.set_status(f"✅ File '{name}' updated ({self.uf_mode.get()})!", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_delete_file(self):
        f = self.content_frame
        self._label(f, "File name")
        self.df_name = self._entry(f, "e.g. notes.txt")
        self.df_confirm = tk.BooleanVar()
        tk.Checkbutton(f, text="I confirm I want to permanently delete this file",
                       variable=self.df_confirm, bg=BG_DARK, fg=TEXT_MUTED,
                       activebackground=BG_DARK, selectcolor=BG_INPUT,
                       font=("Courier", 9)).pack(anchor="w", pady=(10,0))
        self._button(f, "  🗑  Delete File", self._do_delete_file, ERROR)

    def _do_delete_file(self):
        name = self._get_entry_val(self.df_name, "e.g. notes.txt")
        if not name:
            self.set_status("⚠ Please enter a file name.", "warn"); return
        if not self.df_confirm.get():
            self.set_status("⚠ Please confirm deletion.", "warn"); return
        p = Path(name)
        if not p.exists():
            self.set_status("❌ File does not exist!", "error"); return
        try:
            os.remove(p)
            self.set_status(f"✅ File '{name}' deleted.", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_rename_file(self):
        f = self.content_frame
        self._label(f, "Current file name")
        self.ren_old = self._entry(f, "e.g. old_name.txt")
        self._label(f, "New file name")
        self.ren_new = self._entry(f, "e.g. new_name.txt")
        self._button(f, "  🔤  Rename File", self._do_rename_file, ACCENT2)

    def _do_rename_file(self):
        old = self._get_entry_val(self.ren_old, "e.g. old_name.txt")
        new = self._get_entry_val(self.ren_new, "e.g. new_name.txt")
        if not old or not new:
            self.set_status("⚠ Please fill both fields.", "warn"); return
        p = Path(old)
        if not p.exists():
            self.set_status("❌ File not found!", "error"); return
        try:
            p.rename(new)
            self.set_status(f"✅ '{old}' → '{new}'", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_create_folder(self):
        f = self.content_frame
        self._label(f, "Folder name")
        self.fol_name = self._entry(f, "e.g. my_folder")
        self._button(f, "  📁  Create Folder", self._do_create_folder, WARNING)

    def _do_create_folder(self):
        name = self._get_entry_val(self.fol_name, "e.g. my_folder")
        if not name:
            self.set_status("⚠ Please enter a folder name.", "warn"); return
        p = Path(name)
        if p.exists():
            self.set_status("❌ Folder already exists!", "error"); return
        try:
            p.mkdir()
            self.set_status(f"✅ Folder '{name}' created!", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")

    def _build_delete_folder(self):
        f = self.content_frame
        self._label(f, "Folder name")
        self.dfol_name = self._entry(f, "e.g. my_folder")
        self.dfol_confirm = tk.BooleanVar()
        tk.Checkbutton(f, text="I confirm I want to permanently delete this folder",
                       variable=self.dfol_confirm, bg=BG_DARK, fg=TEXT_MUTED,
                       activebackground=BG_DARK, selectcolor=BG_INPUT,
                       font=("Courier", 9)).pack(anchor="w", pady=(10,0))
        self._button(f, "  🗑  Delete Folder", self._do_delete_folder, ERROR)

    def _do_delete_folder(self):
        name = self._get_entry_val(self.dfol_name, "e.g. my_folder")
        if not name:
            self.set_status("⚠ Please enter a folder name.", "warn"); return
        if not self.dfol_confirm.get():
            self.set_status("⚠ Please confirm deletion.", "warn"); return
        p = Path(name)
        if not p.exists():
            self.set_status("❌ Folder not found!", "error"); return
        try:
            p.rmdir()
            self.set_status(f"✅ Folder '{name}' deleted.", "success")
            self.refresh_tree()
        except Exception as e:
            self.set_status(f"❌ Error: {e}", "error")


# ─── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = FileManagerApp(root)
    root.mainloop()