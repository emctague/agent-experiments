"""
    mlx.py - Utilities for detecting if MLX should be used.
"""

import platform
import sys


def should_use_mlx() -> bool:
    return sys.platform == "darwin" and platform.processor() == "arm"

def mlxify(name: str) -> str:
    return f"{name}-mlx" if should_use_mlx() else name
