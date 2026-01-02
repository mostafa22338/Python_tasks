from python_scripts.file_parser import read_delimited, extract_column


def test_read_delimited_returns_rows(tmp_path):
    p = tmp_path / "s.csv"
    p.write_text("a,b\n1,2\n")
    rows = read_delimited(str(p))
    assert isinstance(rows, list)
    assert rows[0]["a"] == "1"


def test_extract_column():
    rows = [{"a": "1"}, {"a": "2"}, {"b": "3"}]
    col = extract_column(rows, "a")
    assert col == ["1", "2"]
