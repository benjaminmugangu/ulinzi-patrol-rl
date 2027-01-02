"""Audit topologique du réseau routier SUMO de Goma (Ticket S1-D3).

Vérifie que le graphe orienté des transitions entre arêtes patrouillables
forme une unique composante fortement connexe (SCC) sans cul-de-sac bloquant
pour l'agent RL (MaskablePPO).
"""

from __future__ import annotations

import json
from pathlib import Path

import networkx as nx
import sumolib

SUMO_DIR = Path(__file__).resolve().parent
NET_FILE = SUMO_DIR / "goma.net.xml"
REPORT_FILE = SUMO_DIR / "network_audit_report.json"


def build_edge_transition_graph(net: sumolib.net.Net) -> nx.DiGraph:
    """Construit le graphe orienté des arêtes reliées par des connexions SUMO valides."""
    graph = nx.DiGraph()
    for edge in net.getEdges():
        edge_id = edge.getID()
        if edge_id.startswith(":"):
            continue
        graph.add_node(edge_id, length=edge.getLength(), speed=edge.getSpeed())

    for edge in net.getEdges():
        src_id = edge.getID()
        if src_id.startswith(":"):
            continue
        for outgoing_edge in edge.getOutgoing():
            dst_id = outgoing_edge.getID()
            if dst_id.startswith(":"):
                continue
            graph.add_edge(src_id, dst_id)

    return graph


def audit_network(net_path: Path = NET_FILE) -> dict:
    """Analyse la connexité et les degrés sortants du réseau SUMO."""
    net = sumolib.net.readNet(str(net_path))
    graph = build_edge_transition_graph(net)

    sccs = list(nx.strongly_connected_components(graph))
    sccs_sorted = sorted(sccs, key=len, reverse=True)
    largest_scc = sccs_sorted[0] if sccs_sorted else set()

    out_degrees = [deg for _, deg in graph.out_degree()]
    dead_ends = sorted([node for node, deg in graph.out_degree() if deg == 0])

    report = {
        "network_file": str(net_path.name),
        "num_nodes_sumo": len(net.getNodes()),
        "num_edges_patrollable": graph.number_of_nodes(),
        "num_edge_transitions": graph.number_of_edges(),
        "num_sccs": len(sccs_sorted),
        "largest_scc_size": len(largest_scc),
        "largest_scc_ratio": round(
            len(largest_scc) / graph.number_of_nodes(), 6
        )
        if graph.number_of_nodes()
        else 0.0,
        "out_degree_min": min(out_degrees) if out_degrees else 0,
        "out_degree_mean": round(sum(out_degrees) / len(out_degrees), 3)
        if out_degrees
        else 0.0,
        "out_degree_max": max(out_degrees) if out_degrees else 0,
        "num_dead_end_edges": len(dead_ends),
        "dead_end_edges_sample": dead_ends[:20],
        "is_fully_strongly_connected": len(sccs_sorted) == 1 and len(dead_ends) == 0,
    }
    return report


def main() -> None:
    report = audit_network(NET_FILE)
    REPORT_FILE.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print("=== RAPPORT D'AUDIT TOPOLOGIQUE SUMO (GOMA) ===")
    for key, value in report.items():
        print(f"  {key}: {value}")
    print(f"\nRapport enregistré dans : {REPORT_FILE}")


if __name__ == "__main__":
    main()
