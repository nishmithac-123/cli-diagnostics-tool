from cli_diagnostics.diagnostics import check_developer_tools


def test_missing_dependency(monkeypatch):
    monkeypatch.setattr(
        "cli_diagnostics.diagnostics.shutil.which",
        lambda tool: None if tool == "git" else "/usr/bin/" + tool
    )

    result = check_developer_tools()

    assert result["tools"]["git"] == "NOT FOUND"
    assert result["status"] == "WARNING"