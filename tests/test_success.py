from cli_diagnostics.diagnostics import collect_diagnostics


def test_diagnostics_success():
    report = collect_diagnostics()

    assert "system" in report
    assert "python_version" in report
    assert "checks" in report

    assert len(report["checks"]) == 4