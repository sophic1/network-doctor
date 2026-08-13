from runner import diagnose_website_connectivity
from interpreter import interpret
from utils.url_parser import extract_hostname
import tkinter as tk

def diagnose():
    user_input = entry.get()
    hostname = extract_hostname(user_input)
    results = diagnose_website_connectivity(hostname)
    report_text = interpret(results)
    report.delete("1.0", tk.END)
    report.insert(tk.END, report_text)

root = tk.Tk()
root.title("Network Doctor")
root.configure(padx=20, pady=20)

label = tk.Label(root, text="Website: ")
label.grid(row = 0, column = 0)
entry = tk.Entry(root, width=40)
entry.grid(row = 1, column = 0)

button = tk.Button(root, text="diagnose", width = 10, command=diagnose)
button.grid(row = 2, column = 0)

report = tk.Text(root, width = 60, height = 15)
report.grid(row = 4, column = 0)

root.mainloop()
