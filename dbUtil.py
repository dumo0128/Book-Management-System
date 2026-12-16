# 数据库链接工具包

from pymysql import Connection

"""
获取数据库数据链接
"""

def getCon():
    con = Connection(
        host="localhost", #主机名
        port=3306, #端口
        user="root", #账号
        password="123456", #密码
        database="db_book", #数据库
        autocommit=True  # 自动提交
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