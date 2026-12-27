import pytest

from ctypes import sizeof
from numpy import array

from igraph_ctypes.constructors import create_empty_graph
from igraph_ctypes._internal.enums import EdgeSequenceType, VertexSequenceType
from igraph_ctypes._internal.conversion import (
    any_to_igraph_bool_t,
    edgelike_to_igraph_int_t,
    edge_selector_to_igraph_es_t,
    igraph_matrix_t_to_numpy_array,
    igraph_matrix_int_t_to_numpy_array,
    igraph_vector_t_to_list,
    igraph_vector_t_to_numpy_array,
    igraph_vector_t_to_numpy_array_view,
    igraph_vector_bool_t_to_list,
    igraph_vector_bool_t_to_numpy_array,
    igraph_vector_bool_t_to_numpy_array_view,
    igraph_vector_int_t_to_list,
    igraph_vector_int_t_to_numpy_array,
    igraph_vector_int_t_to_numpy_array_view,
    igraph_vector_int_list_t_to_list_of_numpy_array,
    igraph_vector_list_t_to_list_of_numpy_array,
    iterable_of_iterable_to_igraph_vector_list_t,
    iterable_of_iterable_to_igraph_vector_int_list_t,
    iterable_to_igraph_vector_bool_t,
    iterable_to_igraph_vector_int_t,
    iterable_to_igraph_vector_t,
    sequence_to_igraph_matrix_t,
    sequence_to_igraph_matrix_int_t,
    vertexlike_to_igraph_int_t,
    vertex_selector_to_igraph_vs_t,
)
from igraph_ctypes._internal.functions import (
    convex_hull_2d,
    create,
    get_adjacency,
    layout_grid,
    ring,
)
from igraph_ctypes._internal.types import (
    igraph_bool_t,
    igraph_es_t,
    igraph_int_t,
    igraph_vs_t,
)
from igraph_ctypes._internal.wrappers import (
    _Matrix,
    _MatrixInt,
    _Vector,
    _VectorBool,
    _VectorInt,
    _VectorIntList,
    _VectorList,
)


@pytest.mark.parametrize("test_input", [None, True, False, 1, 0, 1.5, "", [], ()])
def test_any_to_igraph_bool_t(test_input):
    converted = any_to_igraph_bool_t(test_input)
    assert isinstance(converted, igraph_bool_t)
    assert converted.value is bool(test_input)


@pytest.mark.parametrize(
    "test_input,expected_output", [(1, 1), (-6, None), (8.5, None)]
)
def test_edgelike_to_igraph_int_t(test_input, expected_output):
    if expected_output is None:
        with pytest.raises(ValueError):
            converted = edgelike_to_igraph_int_t(test_input)
    else:
        converted = edgelike_to_igraph_int_t(test_input)
        assert isinstance(converted, igraph_int_t)
        assert converted.value == expected_output


@pytest.mark.parametrize(
    "test_input,expected_output", [(1, 1), (-6, None), (8.5, None)]
)
def test_vertexlike_to_igraph_int_t(test_input, expected_output):
    if expected_output is None:
        with pytest.raises(ValueError):
            converted = vertexlike_to_igraph_int_t(test_input)
    else:
        converted = vertexlike_to_igraph_int_t(test_input)
        assert isinstance(converted, igraph_int_t)
        assert converted.value == expected_output


def test_bool_vector_roundtrip():
    input = [False, 0, True, False, "", "yes", True]
    expected = [bool(x) for x in input]
    expected_array = array(expected, dtype=bool)

    converted = iterable_to_igraph_vector_bool_t(expected)
    assert isinstance(converted, _VectorBool)

    restored = igraph_vector_bool_t_to_list(converted)
    assert restored == expected

    restored_array = igraph_vector_bool_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()

    converted = iterable_to_igraph_vector_bool_t(restored_array)
    assert isinstance(converted, _VectorBool)

    restored_array = igraph_vector_bool_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()


def test_bool_vector_view_roundtrip():
    input = [False, 0, True, False, "", "yes", True]
    expected = [bool(x) for x in input]
    expected_array = array(expected, dtype=bool)

    converted = iterable_to_igraph_vector_bool_t(expected)
    assert isinstance(converted, _VectorBool)

    restored = igraph_vector_bool_t_to_numpy_array_view(converted)
    assert (restored == expected_array).all()

    another_restored = igraph_vector_bool_t_to_numpy_array_view(converted)
    assert (another_restored == expected_array).all()
    assert restored.data == another_restored.data


def test_int_vector_roundtrip():
    input = [1, 4, 7, 11, 8, 3, 5, 6, 2, -6]
    expected = list(input)
    expected_array = array(expected)

    converted = iterable_to_igraph_vector_int_t(expected)
    assert isinstance(converted, _VectorInt)

    restored = igraph_vector_int_t_to_list(converted)
    assert restored == expected

    restored_array = igraph_vector_int_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()

    converted = iterable_to_igraph_vector_int_t(restored_array)
    assert isinstance(converted, _VectorInt)

    restored_array = igraph_vector_int_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()


def test_int_vector_view_roundtrip():
    input = [1, 4, 7, 11, 8, 3, 5, 6, 2, -6]
    expected = list(input)
    expected_array = array(expected)

    converted = iterable_to_igraph_vector_int_t(expected)
    assert isinstance(converted, _VectorInt)

    restored = igraph_vector_int_t_to_numpy_array_view(converted)
    assert (restored == expected_array).all()

    another_restored = igraph_vector_int_t_to_numpy_array_view(converted)
    assert (another_restored == expected_array).all()
    assert restored.data == another_restored.data


def test_real_vector_roundtrip():
    input = [1.23, 4.567, 8.91011, -12.3456]
    expected = list(input)
    expected_array = array(expected)

    converted = iterable_to_igraph_vector_t(expected)
    assert isinstance(converted, _Vector)

    restored = igraph_vector_t_to_list(converted)
    assert restored == expected

    restored_array = igraph_vector_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()

    converted = iterable_to_igraph_vector_t(restored_array)
    assert isinstance(converted, _Vector)

    restored_array = igraph_vector_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()


def test_real_vector_view_roundtrip():
    input = [1.23, 4.567, 8.91011, -12.3456]
    expected = list(input)
    expected_array = array(expected)

    converted = iterable_to_igraph_vector_t(expected)
    assert isinstance(converted, _Vector)

    restored = igraph_vector_t_to_numpy_array_view(converted)
    assert (restored == expected_array).all()

    another_restored = igraph_vector_t_to_numpy_array_view(converted)
    assert (another_restored == expected_array).all()
    assert restored.data == another_restored.data


def test_int_matrix_roundtrip():
    input = [
        [0, 1, 2, 3, 4],
        [10, 11, 12, 13, 14],
        [20, 21, 22, 23, 24],
        [30, 31, 32, 33, 34],
    ]
    expected = list(input)
    expected_array = array(expected)

    converted = sequence_to_igraph_matrix_int_t(expected)
    assert isinstance(converted, _MatrixInt)

    restored_array = igraph_matrix_int_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()

    converted = sequence_to_igraph_matrix_int_t(restored_array)
    assert isinstance(converted, _MatrixInt)

    restored_array = igraph_matrix_int_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()


def test_real_matrix_roundtrip():
    input = [
        [0.123, 1.456, 2.345, 3.443, 4.814],
        [10, 11, 12, 13.234, 14.756],
        [20, 21, 22, 23.111, 24.342],
        [30, 31, 32, 33.7653, 34.145],
    ]
    expected = list(input)
    expected_array = array(expected)

    converted = sequence_to_igraph_matrix_t(expected)
    assert isinstance(converted, _Matrix)

    restored_array = igraph_matrix_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()

    converted = sequence_to_igraph_matrix_t(restored_array)
    assert isinstance(converted, _Matrix)

    restored_array = igraph_matrix_t_to_numpy_array(converted)
    assert (restored_array == expected_array).all()


def _igraph_matrix_element(matrix: _Matrix | _MatrixInt, row: int, col: int):
    # igraph matrices are stored in column-major order
    data = matrix.unwrap()
    return data.data.stor_begin[col * data.nrow + row]


@pytest.mark.parametrize(
    "converter", [sequence_to_igraph_matrix_t, sequence_to_igraph_matrix_int_t]
)
@pytest.mark.parametrize("from_numpy", [False, True])
def test_matrix_storage_order(converter, from_numpy):
    input = [[0, 1, 2], [10, 11, 12]]
    converted = converter(array(input) if from_numpy else input)

    assert converted.unwrap().nrow == 2
    assert converted.unwrap().ncol == 3
    for i, row in enumerate(input):
        for j, value in enumerate(row):
            assert _igraph_matrix_element(converted, i, j) == value


def test_matrix_from_fortran_ordered_numpy_array():
    input = array([[0.5, 1.5, 2.5], [10.5, 11.5, 12.5]], order="F")
    converted = sequence_to_igraph_matrix_t(input)
    assert _igraph_matrix_element(converted, 1, 0) == 10.5
    assert _igraph_matrix_element(converted, 0, 2) == 2.5
    assert (igraph_matrix_t_to_numpy_array(converted) == input).all()


def test_matrix_results_of_igraph_functions():
    # directed path 0 -> 1 -> 2; the adjacency matrix is not symmetric
    g = create([0, 1, 1, 2], 3, True)
    assert get_adjacency(g).tolist() == [[0, 1, 0], [0, 0, 1], [0, 0, 0]]

    # non-square result, filled row by row by igraph
    g = ring(4, False, False, True)
    assert layout_grid(g, 2).tolist() == [[0, 0], [1, 0], [0, 1], [1, 1]]

    # non-square input and output
    points = [[0, 0], [1, 0], [0, 1], [0.2, 0.2]]
    indices, coords = convex_hull_2d(points)
    assert sorted(indices.tolist()) == [0, 1, 2]
    assert sorted(coords.tolist()) == [[0, 0], [0, 1], [1, 0]]


def test_int_vector_list_roundtrip():
    input = [
        [0, 1, 2, 3, 4],
        [10, 11, 12, 13],
        [20, 21, 22],
        [30, 31],
    ]

    converted = iterable_of_iterable_to_igraph_vector_int_list_t(input)
    assert isinstance(converted, _VectorIntList)

    restored_items = igraph_vector_int_list_t_to_list_of_numpy_array(converted)
    assert len(restored_items) == len(input)

    for original_item, restored_item in zip(input, restored_items, strict=True):
        assert (array(original_item) == restored_item).all()


def test_vector_list_roundtrip():
    input = [
        [0.123, 1.456, 2.345, 3.443, 4.814],
        [10, 11, 12, 13.234],
        [20, 21, 22],
        [30, 31, 32, 33.7653],
    ]

    converted = iterable_of_iterable_to_igraph_vector_list_t(input)
    assert isinstance(converted, _VectorList)

    restored_items = igraph_vector_list_t_to_list_of_numpy_array(converted)
    assert len(restored_items) == len(input)

    for original_item, restored_item in zip(input, restored_items, strict=True):
        assert (array(original_item) == restored_item).all()


def test_vertex_selector():
    g = create_empty_graph(5)

    vs = vertex_selector_to_igraph_vs_t(None, g)
    assert vs.unwrap().type == VertexSequenceType.NONE

    vs = vertex_selector_to_igraph_vs_t("all", g)
    assert vs.unwrap().type == VertexSequenceType.ALL

    vs = vertex_selector_to_igraph_vs_t(2, g)
    assert vs.unwrap().type == VertexSequenceType.ONE
    assert vs.unwrap().data.vid == 2

    vs = vertex_selector_to_igraph_vs_t([3, 4, 1], g)
    assert vs.unwrap().type == VertexSequenceType.VECTOR
    vec = vs.unwrap().data.vecptr
    assert igraph_vector_int_t_to_list(vec) == [3, 4, 1]

    with pytest.raises(ValueError):
        vertex_selector_to_igraph_vs_t(-1, g)

    with pytest.raises(ValueError):
        vertex_selector_to_igraph_vs_t(..., g)  # type: ignore


def test_selector_structs_match_c_layout():
    # The type and the largest member of the data union, both padded to 8 bytes
    assert sizeof(igraph_vs_t) == 32
    assert sizeof(igraph_es_t) == 32


def test_edge_selector():
    g = create_empty_graph(5)
    g.add_edges([(0, 1), (1, 2), (2, 4), (4, 0)])

    es = edge_selector_to_igraph_es_t(None, g)
    assert es.unwrap().type == EdgeSequenceType.NONE

    es = edge_selector_to_igraph_es_t("all", g)
    assert es.unwrap().type == EdgeSequenceType.ALL

    es = edge_selector_to_igraph_es_t(2, g)
    assert es.unwrap().type == EdgeSequenceType.ONE
    assert es.unwrap().data.eid == 2

    es = edge_selector_to_igraph_es_t([2, 3, 0], g)
    assert es.unwrap().type == EdgeSequenceType.VECTOR
    vec = es.unwrap().data.vecptr
    assert igraph_vector_int_t_to_list(vec) == [2, 3, 0]

    with pytest.raises(ValueError):
        edge_selector_to_igraph_es_t(-1, g)

    with pytest.raises(ValueError):
        edge_selector_to_igraph_es_t(..., g)  # type: ignore
