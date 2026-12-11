"""
Define the Sphinx domain that regroup all the features of the exec-to-file extension.
"""
from collections.abc import Iterable
from sys import executable
from typing import Any

from docutils.nodes import Element
from docutils.nodes import reference
from sphinx.addnodes import pending_xref
from sphinx.application import Sphinx
from sphinx.builders import Builder
from sphinx.domains import Domain
from sphinx.environment import BuildEnvironment
from sphinx.util.logging import getLogger

from sphinxcontrib.exec_to_file.directive_abstract_exec import \
    EVENT_NAME_EXEC_FINISHED
from sphinxcontrib.exec_to_file.directive_abstract_exec import \
    EVENT_NAME_OVERRIDING_FILE
from sphinxcontrib.exec_to_file.directive_code import ExecCodeDirective
from sphinxcontrib.exec_to_file.directive_file import ExecFileDirective

logger = getLogger("sphinx.exec-to-file")


class ExecToFileDomain(Domain):
    """Domain that regroup all the features of the exec-to-file extension."""
    name = "exec"
    """Name of the domain, i.e. the directive and role prefix."""
    data_version = 0
    """Version of the format of the data attribute cached by Sphinx."""

    @classmethod
    def register(cls, app: Sphinx) -> None:
        """Register the domain and its dependencies in the Sphinx registry."""
        app.add_domain(cls)
        app.add_directive_to_domain(cls.name, ExecCodeDirective.name, ExecCodeDirective)
        app.add_directive_to_domain(cls.name, ExecFileDirective.name, ExecFileDirective)
        app.add_config_value(
            "exec_code_file_markers",
            default="<>",
            rebuild="env",
            types=[tuple, str],
        )
        app.add_event(EVENT_NAME_OVERRIDING_FILE)
        app.add_event(EVENT_NAME_EXEC_FINISHED)
        app.add_config_value(
            "exec_code_runners",
            default={
                None: ["sh", "-c"],  # the default language
                "sh": ["sh", "-c"],
                "python": [executable, "-c"],
            },
            rebuild="env",
            types=[dict],
        )
        app.add_config_value(
            "exec_file_runners",
            default={
                None: ["sh"],  # the default language
                "sh": ["sh"],
                "python": [executable],
            },
            rebuild="env",
            types=[dict],
        )

    def merge_domaindata(self, docnames: Iterable[str], otherdata: dict[str, Any]) -> None:
        """Merge domain data of multiple document coming from different subprocesses.
        Used in Sphinx parallel builds."""

    def resolve_any_xref(
        self, env: BuildEnvironment, fromdocname: str, builder: Builder,
        target: str, node: pending_xref, contnode: Element
    ) -> list[tuple[str, reference]]:
        """Resolve the pending_xref *node* with the given *target* from the :any: role"""
        raise NotImplementedError
