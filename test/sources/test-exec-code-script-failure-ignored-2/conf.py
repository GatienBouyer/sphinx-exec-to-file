from subprocess import CompletedProcess

from sphinx.application import Sphinx

extensions = [
    "sphinxcontrib.exec_to_file",
]

nitpicky = True


def check_exit_code(result: CompletedProcess[bytes]) -> None:
    if "exit_with_2.py" in result.args[2] and result.returncode == 2:
        # an exit code of 2 is ok for this prog.py
        result.returncode = 0


def setup(app: Sphinx) -> None:
    app.connect(
        "exec-capture-finished",
        lambda _app, result: check_exit_code(result),
    )
