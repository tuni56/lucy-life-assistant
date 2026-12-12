
from lucy.app import create_assistant
from lucy.interfaces import cli


def test_cli_water_tracking_flow(monkeypatch, capsys, tmp_path):
    assistant = create_assistant(tmp_path / "cli_test.db")

    monkeypatch.setattr(
        cli,
        "create_assistant",
        lambda: assistant,
    )

    commands = iter(
        [
            "help",
            "log 250",
            "summary",
            "log abc",
            "unknown",
            "exit",
        ]
    )

    monkeypatch.setattr("builtins.input", lambda _: next(commands))

    cli.main()

    output = capsys.readouterr().out

    assert "Available commands:" in output
    assert "Recorded 250 ml of water." in output
    assert "You have consumed 250 ml of water today." in output
    assert "Please enter a valid amount" in output
    assert "Unknown command" in output
    assert "Lucy session ended." in output
