"""
图书类别数据访问对象
"""
from booktypemodel import BookType
import dbUtil


def add(bookType: BookType):
    """
    图书类别添加
    """
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        #自增 null
        cursor.execute(
            "insert into t_booktype (bookTypeName, bookTypeDesc) values (%s, %s)",
            (bookType.bookTypeName, bookType.bookTypeDesc),
        )
        # 执行cursor.fetchone游标会向后移动一行
        # 回受影响的行数，即插入操作影响的行数。
        return cursor.rowcount #返回执行的记录条数
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def list(s_bookTypeName: str):
    # 根据条件查询图书类别信息
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        sql = "select * from t_booktype where 1=1"
        params = []
        if s_bookTypeName.strip() != '':
            # '%' + s_bookTypeName + '%'构建了一个模式，其中 % 是通配符，表示任意数量的任意字符。
            # 精确匹配与模糊匹配：
            # 使用 = 运算符时，SQL查询会执行精确匹配。这意味着只有当 bookTypeName 列的值与 s_bookTypeName 变量的值完全相同时，记录才会被选中。
            # 使用 LIKE 子句与 % 通配符时，查询会执行模糊匹配。这允许你选中 bookTypeName 列中包含 s_bookTypeName 变量值的任何部分的记录。
            sql += " and bookTypeName like %s"
            params.append("%" + s_bookTypeName + "%")
        cursor.execute(sql, params)
        return cursor.fetchall()
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def update(bookType: BookType):
    # 图书类别修改
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute(
            "update t_booktype set bookTypeName = %s, bookTypeDesc = %s where id = %s",
            (bookType.bookTypeName, bookType.bookTypeDesc, bookType.id),
        )
        return cursor.rowcount #返回执行的条数
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def delete(id):
    # 图书类别删除
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute("delete from t_booktype where id = %s", (id,))
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
        return 0 # 返回执行的条数
    finally:
        dbUtil.closeCon(con)
