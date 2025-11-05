# Create a GUI for the calculator using Tkinter

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from Calculator import add, subtract, multiply, divide, power, remainder, calculation_history

# Modernized styles
FONT_BIG = ("Segoe UI", 12)
FONT_MED = ("Segoe UI", 10)
ACCENT = "#2E86AB"

root = tk.Tk()
root.title("Calculator — Modern")
root.geometry("520x420")
root.resizable(True, True)

style = ttk.Style(root)
style.theme_use("clam")
style.configure("TFrame", background="#F4F7FA")
style.configure("TLabel", background="#F4F7FA", font=FONT_MED)
style.configure("TEntry", font=FONT_MED)
style.configure("Accent.TButton", background=ACCENT, foreground="white", font=FONT_MED)
style.map("Accent.TButton", background=[("active", "#1F6280")])
style.configure("Op.TButton", font=FONT_MED, padding=6)
style.configure("Result.TLabel", font=FONT_BIG, foreground="#0A3D62", background="#F4F7FA")

# Utility: entry placeholder
def add_placeholder(entry, text):
    def on_focus_in(e):
        if entry.get() == text:
            entry.delete(0, tk.END)
            entry.config(foreground="black")
    def on_focus_out(e):
        if not entry.get():
            entry.insert(0, text)
            entry.config(foreground="gray50")
    entry.insert(0, text)
    entry.config(foreground="gray50")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

# Main layout
main = ttk.Frame(root, padding=12)
main.grid(sticky="nsew")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=0)

left = ttk.Frame(main)
left.grid(row=0, column=0, sticky="nsew", padx=(0,8))
left.columnconfigure(0, weight=1)

# Inputs
ttk.Label(left, text="First number").grid(row=0, column=0, sticky="w")
entry_a = ttk.Entry(left)
entry_a.grid(row=1, column=0, sticky="ew", pady=(0,8))

ttk.Label(left, text="Second number").grid(row=2, column=0, sticky="w")
entry_b = ttk.Entry(left)
entry_b.grid(row=3, column=0, sticky="ew", pady=(0,8))

add_placeholder(entry_a, "e.g. 12.34")
add_placeholder(entry_b, "e.g. 5")

# Result display
label_result = ttk.Label(left, text="Result will appear here", style="Result.TLabel")
label_result.grid(row=4, column=0, sticky="ew", pady=(6,12))

# Operation buttons (grid modern)
ops_frame = ttk.Frame(left)
ops_frame.grid(row=5, column=0, sticky="ew")
ops = [("+", add), ("−", subtract), ("×", multiply), ("÷", divide), ("^", power), ("%", remainder)]
for i, (sym, fn) in enumerate(ops):
    btn = ttk.Button(ops_frame, text=sym, style="Op.TButton",
                     command=lambda f=fn, s=sym: perform_operation(f, s))
    btn.grid(row=i//3, column=i%3, padx=6, pady=6, sticky="ew")
    ops_frame.columnconfigure(i%3, weight=1)

# Controls row
controls = ttk.Frame(left)
controls.grid(row=6, column=0, sticky="ew", pady=(8,0))
btn_reset = ttk.Button(controls, text="Reset", style="Accent.TButton", command=lambda: reset_all())
btn_reset.grid(row=0, column=0, padx=(0,8))
btn_save = ttk.Button(controls, text="Export History", command=lambda: save_history())
btn_save.grid(row=0, column=1, padx=(0,8))
btn_quit = ttk.Button(controls, text="Exit", command=root.destroy)
btn_quit.grid(row=0, column=2)

# Right: History panel with options
right = ttk.Frame(main)
right.grid(row=0, column=1, sticky="nsew")
ttk.Label(right, text="History").grid(row=0, column=0, sticky="w")
history_frame = ttk.Frame(right, relief="flat")
history_frame.grid(row=1, column=0, sticky="nsew", pady=(6,0))
right.rowconfigure(1, weight=1)
history_frame.columnconfigure(0, weight=1)

list_history = tk.Listbox(history_frame, height=18, width=28, borderwidth=0, highlightthickness=0)
list_history.grid(row=0, column=0, sticky="nsew")
scroll = ttk.Scrollbar(history_frame, orient="vertical", command=list_history.yview)
scroll.grid(row=0, column=1, sticky="ns")
list_history.config(yscrollcommand=scroll.set)

# History controls
hist_controls = ttk.Frame(right)
hist_controls.grid(row=2, column=0, sticky="ew", pady=(8,0))
btn_clear_history = ttk.Button(hist_controls, text="Clear", command=lambda: clear_history())
btn_clear_history.grid(row=0, column=0, padx=(0,6))
btn_toggle = ttk.Button(hist_controls, text="Hide", command=lambda: toggle_history())
btn_toggle.grid(row=0, column=1)

# Populate existing history
for item in calculation_history:
    list_history.insert(tk.END, item)

# --- Functions used by buttons ---
def perform_operation(fn, symbol):
    a_str = entry_a.get().strip()
    b_str = entry_b.get().strip()
    if not a_str or a_str.startswith("e.g.") or not b_str or b_str.startswith("e.g."):
        messagebox.showwarning("Input required", "Please enter both numbers.")
        return
    try:
        a = float(a_str)
        b = float(b_str)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers.")
        return
    try:
        if symbol == "÷":
            res = fn(a, b)  # divide may raise
        else:
            res = fn(a, b)
        text = f"{a} {symbol} {b} = {res}"
    except ZeroDivisionError:
        text = f"{a} {symbol} {b} = None (division by zero)"
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return
    label_result.config(text=text)
    calculation_history.append(text)
    list_history.insert(tk.END, text)

def reset_all():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    add_placeholder(entry_a, "e.g. 12.34")
    add_placeholder(entry_b, "e.g. 5")
    label_result.config(text="Result will appear here")

def clear_history():
    if not calculation_history:
        return
    if not messagebox.askyesno("Clear history", "Clear all saved history?"):
        return
    calculation_history.clear()
    list_history.delete(0, tk.END)

def save_history():
    if not calculation_history:
        messagebox.showinfo("No history", "There is no history to save.")
        return
    path = filedialog.asksaveasfilename(defaultextension=".txt",
                                        filetypes=[("Text files","*.txt"),("All files","*.*")],
                                        title="Export history")
    if not path:
        return
    try:
        with open(path, "w", encoding="utf-8") as f:
            for line in calculation_history:
                f.write(line + "\n")
        messagebox.showinfo("Exported", f"History saved to:\n{path}")
    except Exception as e:
        messagebox.showerror("Save error", str(e))

# History interactions: double-click to copy or re-use
def on_history_double(event):
    sel = list_history.curselection()
    if not sel:
        return
    text = list_history.get(sel[0])
    # copy to clipboard
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "Selected history copied to clipboard.")

def on_history_right(event):
    # show menu for copy / re-use
    sel = list_history.curselection()
    if not sel:
        return
    menu = tk.Menu(root, tearoff=0)
    menu.add_command(label="Copy", command=lambda: copy_history_item(sel[0]))
    menu.add_command(label="Use as input", command=lambda: use_history_item(sel[0]))
    menu.tk_popup(event.x_root, event.y_root)

def copy_history_item(idx):
    text = list_history.get(idx)
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "History copied to clipboard.")

def use_history_item(idx):
    text = list_history.get(idx)
    # try to parse "a op b = result"
    try:
        parts = text.split("=")[0].strip().split()
        if len(parts) >= 3:
            entry_a.delete(0, tk.END)
            entry_b.delete(0, tk.END)
            entry_a.insert(0, parts[0])
            entry_b.insert(0, parts[2])
    except:
        pass

list_history.bind("<Double-Button-1>", on_history_double)
list_history.bind("<Button-3>", on_history_right)  # right-click

# toggle history visibility
_history_visible = True
def toggle_history():
    global _history_visible
    if _history_visible:
        history_frame.grid_remove()
        btn_toggle.config(text="Show")
        _history_visible = False
    else:
        history_frame.grid()
        btn_toggle.config(text="Hide")
        _history_visible = True

# Keyboard: Enter to compute using + by default
def on_enter(event):
    perform_operation(add, "+")
root.bind("<Return>", on_enter)

# Start UI
if __name__ == "__main__":
    root.mainloop()