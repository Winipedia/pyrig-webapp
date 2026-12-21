"""Explicit references for reviewed dead code false positives."""

from pyrig.rig.configs.base.config_file import ConfigFile
from pyrig.rig.configs.base.copy_module import CopyModuleConfigFile
from pyrig.rig.configs.base.shell import ShellConfigFile
from pyrig.rig.configs.base.string_ import StringConfigFile
from pyrig.rig.configs.base.workflow import WorkflowConfigFile
from pyrig.rig.tools.base.hooks import VersionControlHookTool
from pyrig.rig.tools.base.tool import Tool
from pyrig_containers.rig.configs.containers.file import ContainerfileConfigFile

from pyrig_webapp.rig.configs.containers.compose import ComposeConfigFile
from pyrig_webapp.rig.configs.web_app.config import WebAppConfigFile
from pyrig_webapp.rig.configs.web_app.entry_point import EntryPointConfigFile
from pyrig_webapp.rig.configs.web_app.server import WebServerConfigFile

_CONFIG_FILE_OVERRIDES = (
    ComposeConfigFile.service_app_cpus,
    ComposeConfigFile.service_app_memory,
    ConfigFile.extension,
    ConfigFile.extension_separator,
    ConfigFile.is_correct,
    ContainerfileConfigFile.command_args,
    CopyModuleConfigFile.copy_module,
    ShellConfigFile.script,
    StringConfigFile.content,
    WorkflowConfigFile.workflow_triggers,
)
_CONFIG_FILES = (
    EntryPointConfigFile,
    WebAppConfigFile,
    WebServerConfigFile,
)
_TOOL_OVERRIDES = (
    Tool.dev_dependencies,
    Tool.group,
    Tool.image_url,
    Tool.link_url,
    Tool.runtime_dependencies,
    VersionControlHookTool.hooks,
)
