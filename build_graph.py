import networkx as nx
import matplotlib.pyplot as plt


def build_graph(result):
    graph = nx.DiGraph()

    subject = result.get("subject")
    verb = result.get("verb")
    obj = result.get("object")

    details = result.get("details") or {}

    mu_subj = details.get("mu_subj", 0.0)
    mu_obj = details.get("mu_obj", 0.0)
    mu_sv = details.get("mu_sv", 0.0)
    mu_vo = details.get("mu_vo", 0.0)

    w_subj = (mu_subj + mu_sv) / 2 if subject and verb else 0.0
    w_obj = (mu_obj + mu_vo) / 2 if obj and verb else 0.0

    if subject:
        graph.add_node(subject)
    if verb:
        graph.add_node(verb)
    if obj:
        graph.add_node(obj)

    if subject and verb:
        graph.add_edge(subject, verb, relation="nsubj", weight=w_subj)

    if obj and verb:
        graph.add_edge(obj, verb, relation="obj", weight=w_obj)

    return graph


def print_graph(graph):
    print("Graph nodes:")
    for node in graph.nodes:
        print(f"  - {node}")

    print("Graph edges:")
    for source, target, data in graph.edges(data=True):
        relation = data.get("relation", "")
        weight = data.get("weight", 0.0)
        print(f"  {source} --{relation}({weight:.2f})--> {target}")


def draw_graph(graph, save_path="graph_output.png"):
    if len(graph.nodes) == 0:
        print("No graph to draw.")
        return

    pos = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(8, 5))
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_size=2500,
        font_size=10,
        arrows=True
    )

    edge_labels = {}
    for u, v, data in graph.edges(data=True):
        relation = data.get("relation", "")
        weight = data.get("weight", 0.0)
        edge_labels[(u, v)] = f"{relation} ({weight:.2f})"

    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, font_size=9)

    plt.title("Fuzzy Graph Representation")
    plt.savefig(save_path, bbox_inches="tight")
    plt.close()

    print(f"Graph image saved as: {save_path}")
