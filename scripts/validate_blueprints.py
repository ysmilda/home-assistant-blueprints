"""Validate blueprints against Home Assistant's own blueprint schema.

Loads each file with HA's YAML loader (so `!input` tags resolve) and builds a
`Blueprint`, which checks the metadata/selector schema and that every `!input`
reference has a matching input definition.
"""

import importlib
import sys
from pathlib import Path

from homeassistant.components.blueprint.models import Blueprint
from homeassistant.exceptions import HomeAssistantError
from homeassistant.util.yaml import load_yaml

# Per-domain schema HA uses when it loads a blueprint of that domain.
SCHEMAS = {
    "automation": ("homeassistant.components.automation.config", "AUTOMATION_BLUEPRINT_SCHEMA"),
    "script": ("homeassistant.components.blueprint.schemas", "BLUEPRINT_SCHEMA"),
}

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
ROOT = REPO / "blueprints"

failed = False
for path in sorted(ROOT.glob("*/**/*.yaml")):
    domain = path.relative_to(ROOT).parts[0]
    module, name = SCHEMAS[domain]
    schema = getattr(importlib.import_module(module), name)
    try:
        Blueprint(load_yaml(path), path=str(path), expected_domain=domain, schema=schema)
    except (HomeAssistantError, ValueError) as err:
        failed = True
        print(f"::error file={path.relative_to(ROOT.parent)}::{err}")
    else:
        print(f"ok  {path.relative_to(ROOT.parent)}")

sys.exit(1 if failed else 0)
