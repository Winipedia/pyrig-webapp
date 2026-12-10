"""Tool wrapper for the pyrig CLI itself, including new-project initialization."""

from typing import Any, override

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.pyrigger import Pyrigger as BasePyrigger

from pyrig_webapp.rig.tools.web_app.framework import WebAppFramework


class Pyrigger(BasePyrigger):
    """Customized Pyrigger to integrate webapp functionality."""

    @override
    def setup_steps(self) -> tuple[tuple[Args, dict[str, Any]], ...]:
        """Return setup steps with compilation and line-ending normalization after sync.

        The added commands run during initialization, before the initial commit.
        """
        steps = list(super().setup_steps())
        index = steps.index(self.step_synchronize_project())
        steps.insert(index + 1, (WebAppFramework.I.compile_args(), {}))
        return tuple(steps)
