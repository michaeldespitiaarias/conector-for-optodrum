"""
The standalone build only contains the modules PyInstaller can see; one
loaded only by name at run time has to be listed in build.spec.
"""
import os
import re

_ROOT = os.path.join(os.path.dirname(__file__), "..")
_SPEC = os.path.join(os.path.dirname(__file__), "..", "packaging",
                     "build.spec")


def test_the_spanish_interface_is_bundled():
    with open(_SPEC, encoding="utf-8") as fh:
        block = re.search(r"hiddenimports=\[(.*?)\]", fh.read(), re.S)
    assert "locale_es" in re.findall(r'"([^"]+)"', block.group(1))


def test_the_license_is_bundled_and_readable():
    with open(_SPEC, encoding="utf-8") as fh:
        spec = fh.read()
    for name in ("LICENSE", "NOTICE"):
        if os.path.exists(os.path.join(_ROOT, name)):
            assert f'os.path.join(ROOT, "{name}"), "."' in spec, name
    from runtime_support import license_text
    assert "PolyForm Noncommercial License 1.0.0" in license_text()
