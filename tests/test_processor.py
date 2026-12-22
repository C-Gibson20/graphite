from heterograph import HGraph

from graphite import GraphProcessor


def test_created_vertex_ids_follow_the_order_in_the_rewrite():
    graph = HGraph()
    graph.add_vx(2)
    graph.add_edge(0, 1)
    created = {}

    def finalize(g, **bind):
        created.update(bind)
        return True

    GraphProcessor(snapshot=False).run(
        graph, select="a => b", rewrite="a => p => q => r => s => t => u => b",
        finalize=finalize,
    )
    assert [created[name] for name in "pqrstu"] == [2, 3, 4, 5, 6, 7]
