import tkinter as tk
from tkinter import ttk


def update_output():
    combined = f"{entry1.get()} {entry2.get()} {entry3.get()}"
    output_var.set(combined)

root = tk.Tk()
root.title("User Input Form")

options1 = ["Apple", "Banana", "Cherry"]
options2 = ["Red", "Green", "Blue"]
options3 = ["Small", "Medium", "Large"]

selected1 = tk.StringVar(value=options1[0])
selected2 = tk.StringVar(value=options2[0])
selected3 = tk.StringVar(value=options3[0])

# Input fields
ttk.Label(root, text="Field 1:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry1 = ttk.Combobox(root, textvariable=selected1, values=options1, state="readonly")
#entry1 = ttk.Entry(root)
entry1.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(root, text="Field 2:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry2 = ttk.Combobox(root, textvariable=selected2, values=options2, state="readonly")
#entry2 = ttk.Entry(root)
entry2.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(root, text="Field 3:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
entry3 = ttk.Combobox(root, textvariable=selected3, values=options3, state="readonly")
#entry3 = ttk.Entry(root)
entry3.grid(row=2, column=1, padx=5, pady=5)

# Update button
update_btn = ttk.Button(root, text="Update", command=update_output)
update_btn.grid(row=3, column=0, columnspan=2, pady=10)

# Output field
output_var = tk.StringVar()
ttk.Label(root, text="Output:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
output_entry = ttk.Entry(root, textvariable=output_var, state="readonly")
output_entry.grid(row=4, column=1, padx=5, pady=5)

root.mainloop()