"""The core stays free of any field of use."""

import re
from pathlib import Path

import teachingsignal

ROOT = Path(teachingsignal.__file__).parent


def test_core_does_not_mention_tutoring():
    files = [*ROOT.glob("*.py"), ROOT / "domains" / "__init__.py"]
    assert len(files) > 5
    for path in files:
        found = re.findall(
            r"tutor|student|learner|teacher|pedagog|classroom", path.read_text(), re.IGNORECASE
        )
        assert not found, f"{path.name}: {found}"
