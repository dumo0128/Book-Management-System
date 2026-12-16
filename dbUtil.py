"""数据库连接工具。"""

import os
from pathlib import Path

from pymysql import Connection

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
DB_CONFIG_KEYS = ("DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD", "DB_NAME")


def loadEnvFile(path: Path):
    """用标准库读取 .env 文件到环境变量，已存在的环境变量不会被覆盖。"""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


loadEnvFile(ENV_FILE)


def getCon():
    """获取数据库连接。"""
    missing = [key for key in DB_CONFIG_KEYS if os.getenv(key) is None]
    if missing:
        raise RuntimeError(
            "缺少数据库配置：" + ", ".join(missing)
            + "。请复制项目根目录的 .env.example 为 .env 并填写。"
        )
    con = Connection(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        autocommit=True,  # 自动提交
    )
    return con


def closeCon(con: Connection):
    """
    关闭连接数据库
    """
    if con:
        con.close()

#测试
if __name__ == '__main__':
    con = None
    try:
        con = getCon()
        cursor = con.cursor() #获取游标
        cursor.execute("select * from t_user")
        print(cursor.fetchall())
    except Exception as e:
        print(e)
    finally:
        closeCon(con)
