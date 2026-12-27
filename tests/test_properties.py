from numpy import array
from numpy.testing import assert_array_equal

from igraph_ctypes.constructors import create_square_lattice
from igraph_ctypes.conversion import get_edge_list
from igraph_ctypes._internal.functions import (
    betweenness_subset,
    create,
    edge_betweenness_subset,
)


def test_get_edge_list():
    g = create_square_lattice([4, 3])

    edges = get_edge_list(g)
    assert_array_equal(
        edges,
        array(
            [
                [0, 1],
                [0, 4],
                [1, 2],
                [1, 5],
                [2, 3],
                [2, 6],
                [3, 7],
                [4, 5],
                [4, 8],
                [5, 6],
                [5, 9],
                [6, 7],
                [6, 10],
                [7, 11],
                [8, 9],
                [9, 10],
                [10, 11],
            ]
        ),
    )


def test_betweenness_subset():
    g = create([0, 1, 1, 2, 2, 3, 3, 4], directed=True)

    result = betweenness_subset(g, sources=[0], targets=[3], vids=[1, 3, 2])
    assert_array_equal(result, [1, 0, 1])

    result = edge_betweenness_subset(g, sources=[0], targets=[3], eids=[0, 3, 1])
    assert_array_equal(result, [1, 0, 1])
