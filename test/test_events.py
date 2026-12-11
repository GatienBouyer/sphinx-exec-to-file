"""Test the emition of the extension events."""
from subprocess import CompletedProcess
from unittest.mock import MagicMock

import pytest
from sphinx.testing.util import SphinxTestApp


@pytest.mark.sphinx(
    buildername="text",
    testroot="exec-code-overwrite-file",
)
def test_event_existing_file(app: SphinxTestApp) -> None:
    """Test the event emition for file that already exists."""
    mock = MagicMock()
    app.connect("exec-capture-an-existing-file", mock)
    app.build()
    mock.assert_called_once_with(app, app.srcdir / "data.csv")


@pytest.mark.sphinx(
    buildername="text",
    testroot="exec-code-lang-default",
)
def test_event_finish_execution(app: SphinxTestApp) -> None:
    """Test the event emition for the end of the execution."""
    mock = MagicMock()
    app.connect("exec-capture-finished", mock)
    app.build()

    # CompletedProcess can't be compared by default
    def compare(self: CompletedProcess[bytes], other: CompletedProcess[bytes]) -> bool:
        return self.args == other.args and self.returncode == other.returncode

    CompletedProcess.__eq__ = compare  # type: ignore

    out_file = app.srcdir / 'data.csv'
    res: CompletedProcess[bytes] = CompletedProcess(["sh", "-c", f"prog.py {out_file}"], 0)
    mock.assert_called_once_with(app, res)
    out_file.unlink()  # for next test, the build dir is shared
