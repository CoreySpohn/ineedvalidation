"""Shared facts about the machine the tests are running on."""

import importlib.util
import os
import shutil

from hypothesis import settings

HAVE_BINARIES = bool(shutil.which("d2") and shutil.which("rsvg-convert"))

# hwoutils is optional, and released versions may not include the budget plugin.
pytest_plugins = []
if (
    importlib.util.find_spec("hwoutils") is not None
    and importlib.util.find_spec("hwoutils.testbudget") is not None
):
    pytest_plugins.append("hwoutils.testbudget.plugin")
if importlib.util.find_spec("hwoutils.internal_refs") is not None:
    pytest_plugins.append("hwoutils.internal_refs")

# Drawn shapes are programs, so the quick tier draws the same examples every run: the
# unique-program count the CI gate compares must not move with the hypothesis seed.
settings.register_profile("quick", max_examples=25, deadline=None, derandomize=True)
settings.register_profile("nightly", max_examples=200, deadline=None)
settings.load_profile(os.environ.get("HYPOTHESIS_PROFILE", "quick"))
