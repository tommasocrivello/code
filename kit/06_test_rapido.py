# [TEST DAO / MODEL] Lancia questo file da PyCharm senza cliccare ogni volta sulla GUI!
from database.dao import DAO
from model.model import Model


def test_dao():
    nodi = DAO.read_all_nodi()
    print(f"Nodi letti: {len(nodi)} | Primo: {nodi[0] if nodi else None}")


def test_model():
    m = Model()
    m.build_weighted_graph(2000)
    print(f"Grafo: {m.G.number_of_nodes()} nodi, {m.G.number_of_edges()} archi")

    min_p, max_p = m.get_edges_weight_min_max()
    print(f"Pesi: min={min_p}, max={max_p}")

    # [CONFRONTO] Verifica che NetworkX e Ricorsione diano lo stesso peso
    p_nx, w_nx = m.get_shortest_path_nx(50.0)
    p_rec, w_rec = m.get_shortest_path_recursive(50.0)
    print(f"NX: {w_nx:.2f} ({len(p_nx)} nodi) | REC: {w_rec:.2f} ({len(p_rec)} nodi)")


if __name__ == "__main__":
    # test_dao()
    test_model()
