"""项目路径工具：统一使用相对项目根目录的路径，避免写死本机绝对路径。"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ICON_DIR = BASE_DIR / "icon"


def getIconPath(filename: str) -> str:
    """返回 icon 目录下指定文件的路径，统一使用正斜杠，便于 Qt 样式表使用。"""
    return (ICON_DIR / filename).as_posix()
