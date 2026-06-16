from graphviz import Digraph

graph = Digraph("RecursionTree")

with open("trace.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    parts = line.strip().split()

    node_id = parts[0]
    parent_id = parts[1]
    label = " ".join(parts[2:])

    graph.node(node_id, label)

    if parent_id != "0":
        graph.edge(parent_id, node_id)

graph.render(
    filename="recursion_tree",
    format="png",
    cleanup=True
)


print("Tree generated")
print("PNG regenerated successfully")