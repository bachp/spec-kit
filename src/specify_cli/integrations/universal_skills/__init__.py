"""Universal skills integration — agent-agnostic skill install target.

Installs ``speckit-<name>/SKILL.md`` skills to ``.agents/skills/``,
the standard path recognized by Codex CLI, Gemini CLI, Cursor,
Rovo Dev, and other agents that follow the agentskills.io spec.

Unlike agent-specific integrations, this target has no CLI requirement
and produces generic SKILL.md files without agent-specific frontmatter
injection.
"""

from __future__ import annotations

from ..base import SkillsIntegration


class UniversalSkillsIntegration(SkillsIntegration):
    """Universal skills integration — installs to .agents/skills/.

    Subclass of ``SkillsIntegration`` with:
    - ``requires_cli: False`` — no executable check needed
    - ``install_url: None`` — nothing external to install
    - Generic SKILL.md output (no agent-specific post-processing)
    """

    key = "universal-skills"
    config = {
        "name": "Universal Skills",
        "folder": ".agents/",
        "commands_subdir": "skills",
        "install_url": None,
        "requires_cli": False,
    }
    registrar_config = {
        "dir": ".agents/skills",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": "/SKILL.md",
    }
    context_file = "AGENTS.md"
