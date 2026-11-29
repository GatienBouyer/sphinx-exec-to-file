"""Test the event handling for alrady existing captured files."""
from filecmp import dircmp
from pathlib import Path

import pytest
from sphinx.testing.util import SphinxTestApp

# pylint: disable=duplicate-code


@pytest.mark.sphinx(
    buildername="text",
    testroot="exec-code-overwrite-file",
)
def test_user_error_overwrite_file(app: SphinxTestApp) -> None:
    """Test the warning for duplicate file captures."""
    app.build()
    warnings = app.warning.getvalue()
    assert "'exec:code' will overwrite the file " in warnings


@pytest.mark.sphinx(
    buildername="text",
    testroot="exec-code-overwrite-file-from-stdout",
)
def test_user_error_overwrite_file_from_stdout(app: SphinxTestApp) -> None:
    """Test the warning for duplicate file captures using capture-stdout."""
    app.build()
    warnings = app.warning.getvalue()
    assert "'exec:code' will overwrite the file " in warnings
