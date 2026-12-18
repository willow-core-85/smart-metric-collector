from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_8e93b2():
    raw = [" foxtrot ", "prism\n", "  ", "alpha"]
    assert process_data(raw) == ["foxtrot", "prism", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
