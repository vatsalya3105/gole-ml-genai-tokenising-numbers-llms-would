"""
Python adapter for the official @gole-number-system/gole-core package.

All Gole conversions are handled by the official Node.js package.
"""

import json
import subprocess


def _call_gole_core(fn_name, value):
    """Call a function from the official Gole Core package using Node.js."""

    script = (
        "const gole = require('@gole-number-system/gole-core');"
        f"const result = gole.{fn_name}({json.dumps(value)});"
        "console.log(JSON.stringify(result));"
    )

    result = subprocess.run(
        ["node", "-e", script],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="strict",
        check=True
    )

    output = result.stdout.strip()

    if not output:
        raise ValueError(
            f"The Gole Core function '{fn_name}' returned an empty result."
        )

    return json.loads(output)


def golePairs(number):
    """Convert a number into two-digit Gole pairs."""
    return _call_gole_core("golePairs", number)


def goleCount(number):
    """Return the number of Gole pairs."""
    return _call_gole_core("goleCount", number)


def toGole(number):
    """Convert a decimal number into Gole representation."""
    return _call_gole_core("toGole", number)


def fromGole(gole_str):
    """Convert a Gole representation back into a decimal number."""
    return _call_gole_core("fromGole", gole_str)


def toGolePUA(number):
    """Convert a number into Gole Private Use Area characters."""
    return _call_gole_core("toGolePUA", number)


def fromGolePUA(gole_str):
    """Convert Gole Private Use Area characters back into a number."""
    return _call_gole_core("fromGolePUA", gole_str)