import os

from pathlib import Path
from pytest import fixture, mark, raises

from igraph_ctypes._internal import conversion
from igraph_ctypes._internal.functions import read_graph_edgelist, write_graph_leda
from igraph_ctypes.constructors import create_graph_from_edge_list
from igraph_ctypes.errors import IgraphError
from igraph_ctypes.io import write_graph_edgelist


@fixture
def simple_graph():
    return create_graph_from_edge_list([0, 1, 1, 2], directed=False)


@fixture
def invalid_edgelist(tmp_path) -> Path:
    path = tmp_path / "invalid.txt"
    path.write_bytes(b"0 1\nxx yy\n" + b"1 2\n" * 20)
    return path


@fixture
def open_streams(monkeypatch):
    """Set of the C streams that were opened but not closed yet."""
    streams = set()
    fdopen, fclose = conversion.fdopen, conversion.fclose

    def address(file_ptr):
        return conversion.addressof(file_ptr.contents)

    def tracked_fdopen(fd, mode):
        file_ptr = fdopen(fd, mode)
        streams.add(address(file_ptr))
        return file_ptr

    def tracked_fclose(file_ptr):
        streams.remove(address(file_ptr))
        return fclose(file_ptr)

    monkeypatch.setattr(conversion, "fdopen", tracked_fdopen)
    monkeypatch.setattr(conversion, "fclose", tracked_fclose)
    return streams


def test_streams_are_closed(simple_graph, invalid_edgelist, tmp_path, open_streams):
    path = tmp_path / "edges.txt"

    write_graph_edgelist(simple_graph, path)
    assert not open_streams

    read_graph_edgelist(path)
    assert not open_streams

    with raises(IgraphError):
        read_graph_edgelist(invalid_edgelist)
    assert not open_streams


def test_file_objects_stay_open(simple_graph, tmp_path):
    path = tmp_path / "edges.txt"

    with path.open("w") as fp:
        fp.write("5 6\n")
        write_graph_edgelist(simple_graph, fp)
        fp.write("7 8\n")
    assert path.read_text() == "5 6\n0 1\n1 2\n7 8\n"

    with path.open("rb") as fp:
        assert read_graph_edgelist(fp) is not None
        fp.seek(0)
        assert fp.read() == path.read_bytes()


def test_output_is_flushed_when_writing_fails(simple_graph, tmp_path):
    # Unwritten data must not stay in the buffer of the stream. It would be
    # written when the process exits, possibly into an unrelated file.
    path = tmp_path / "graph.leda"
    simple_graph.vattrs.set("name", ["a", "b", "c"])
    simple_graph.eattrs.set("label", ["valid", "not\nvalid"])

    with raises(IgraphError, match="newline"):
        write_graph_leda(simple_graph, path, "name", "label")
    assert path.read_text().startswith("LEDA.GRAPH")


@mark.skipif(not os.path.exists("/dev/full"), reason="requires /dev/full")
def test_write_errors_are_reported(simple_graph):
    with raises(OSError, match="No space left"):
        write_graph_edgelist(simple_graph, "/dev/full")


def test_file_position_after_failed_read(invalid_edgelist):
    with invalid_edgelist.open("rb", buffering=0) as fp:
        with raises(IgraphError):
            read_graph_edgelist(fp)
        assert fp.tell() < invalid_edgelist.stat().st_size


def test_reading_does_not_flush_file_object(simple_graph, tmp_path):
    path = tmp_path / "edges.txt"
    write_graph_edgelist(simple_graph, path)

    class Reader:
        def __init__(self, fp):
            self.fileno = fp.fileno

        def flush(self):
            raise OSError("flush() is not supported")

    with path.open("rb") as fp:
        assert read_graph_edgelist(Reader(fp)) is not None
