#!/usr/bin/env python3
"""Emit the front-page image as /output/entry.png (stdlib only)."""

import os
import shutil

ROOT = os.path.dirname(os.path.realpath(__file__))


def emit():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "entry.png"),
                    os.path.join(target, "entry.png"))


if __name__ == "__main__":
    emit()
