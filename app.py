import customtkinter as ctk
import subprocess

# setting dark mode because it looks cleaner
ctk.set_appearance_mode("dark")

# Main window
app = ctk.CTk()
app.title("AlgoVision")
app.geometry("700x500")

title = ctk.CTkLabel(
    app,
    text="AlgoVision",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)

# user can enter n here for fibonacci visualization
input_label = ctk.CTkLabel(
    app,
    text="Enter n for Fibonacci Recursion Tree"
)
input_label.pack()

n_entry = ctk.CTkEntry(app, width=100)
n_entry.insert(0, "5")
n_entry.pack(pady=10)

# paste any supported algorithm code
code_label = ctk.CTkLabel(
    app,
    text="Paste C++ Code"
)
code_label.pack()

code_box = ctk.CTkTextbox(
    app,
    width=600,
    height=120
)
code_box.pack(pady=10)

# output section
result_label = ctk.CTkLabel(
    app,
    text="Output",
    font=("Arial", 18, "bold")
)
result_label.pack()

# output from tracers will appear here
output_box = ctk.CTkTextbox(app, width=600, height=250)
output_box.pack(pady=20)


# Reads whatever the C++ tracer generated
def display_trace():
    try:
        with open("trace.txt", "r") as file:
            data = file.read()

        output_box.delete("1.0", "end")
        output_box.insert("end", data)

    except Exception:
        output_box.delete("1.0", "end")
        output_box.insert("end", "No trace file found.")


# Generate recursion tree and open the image
def run_recursion():
    result_label.configure(text="Recursion Tree")

    n = n_entry.get()

    subprocess.run(
        ["./recursion_tracer.exe"],
        input=f"{n}\n",
        text=True
    )

    # convert trace into graphviz image
    subprocess.run(["python", "tree_generator.py"])

    # open the generated png automatically
    subprocess.run(["start", "recursion_tree.png"], shell=True)

    output_box.delete("1.0", "end")
    output_box.insert(
        "end",
        f"Generated recursion tree for fib({n}).\n\nOpened recursion_tree.png"
    )


# DFS visualization
def run_dfs():
    result_label.configure(text="DFS Traversal Order")

    subprocess.run(["./dfs_tracer.exe"])

    with open("trace.txt", "r") as file:
        data = file.read().strip()

    output_box.delete("1.0", "end")

    # convert spaces to arrows for better readability
    output_box.insert("end", data.replace(" ", " -> "))


# bfs visualization
def run_bfs():
    result_label.configure(text="BFS Traversal Order")

    subprocess.run(["./bfs_tracer.exe"])

    with open("trace.txt", "r") as file:
        data = file.read().strip()

    output_box.delete("1.0", "end")
    output_box.insert("end", data.replace(" ", " -> "))


# Binary search tracing
def run_binary_search():
    result_label.configure(text="Binary Search Steps")

    subprocess.run(["./binary_search_tracer.exe"])

    display_trace()


# Very basic pattern matching for now
# can be improved later
def analyze_code():

    code = code_box.get("1.0", "end").lower()

    # detect fibonacci recursion
    if "fib(" in code:
        run_recursion()

    # detect dfs implementation
    elif "dfs(" in code:
        run_dfs()

    # detect bfs implementation
    elif "bfs(" in code:
        run_bfs()

    # detect binary search
    elif "while(low <= high)" in code or "binarysearch" in code:
        run_binary_search()

    # fallback if algorithm is not supported yet
    else:
        result_label.configure(text="Unknown Algorithm")

        output_box.delete("1.0", "end")
        output_box.insert(
            "end",
            "Algorithm not recognized yet."
        )


# Main controls
ctk.CTkButton(
    app,
    text="Analyze Code",
    command=analyze_code
).pack(pady=10)

ctk.CTkButton(
    app,
    text="Recursion Tree",
    command=run_recursion
).pack(pady=5)

ctk.CTkButton(
    app,
    text="DFS Traversal",
    command=run_dfs
).pack(pady=5)

ctk.CTkButton(
    app,
    text="BFS Traversal",
    command=run_bfs
).pack(pady=5)

ctk.CTkButton(
    app,
    text="Binary Search",
    command=run_binary_search
).pack(pady=5)

app.mainloop()