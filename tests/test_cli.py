from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_22e8c4():
    raw = [" quartz ", "alpha\n", "  ", "nord"]
    assert process_data(raw) == ["quartz", "alpha", "nord"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
