"""
Thin Python adapter for the official @gole-number-system/gole-core package.

There is no official Python package listed in eSetu's documentation.
This adapter calls the official Node.js package directly instead of
creating our own Gole conversion or mapping logic.
"""

import json
import subprocess


def _call_gole_core(fn_name, value):
    """
    Call a function from the official Gole Node.js package.
    """

    allowed_functions = {
        "toGole",
        "golePairs",
        "goleCount",
        "fromGole",
        "toGolePUA",
    }

    if fn_name not in allowed_functions:
        raise ValueError(f"Unsupported Gole function: {fn_name}")

    script = f"""
const gole = require('@gole-number-system/gole-core');

const value = {json.dumps(value)};
const result = gole.{fn_name}(value);

console.log(JSON.stringify(result));
"""

    result = subprocess.run(
        ["node", "-e", script],
        capture_output=True,
        text=True,
        check=True
    )

    return json.loads(result.stdout.strip())


def toGole(number):
    """Convert a decimal number into Gole representation."""
    return _call_gole_core("toGole", number)


def golePairs(number):
    """Get Gole digit pairs using the official package."""
    return _call_gole_core("golePairs", number)


def goleCount(number):
    """Count Gole digits using the official package."""
    return _call_gole_core("goleCount", number)


def fromGole(gole_string):
    """Convert a Gole number back into decimal representation."""
    return _call_gole_core("fromGole", gole_string)


def toGolePUA(number):
    """Convert a decimal number into Gole PUA representation."""
    return _call_gole_core("toGolePUA", number)
