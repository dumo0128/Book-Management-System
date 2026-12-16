# 根据图书类别ID查询图书数量
from BookModel import Book
import dbUtil

"""
图书数据访问对象
"""

def countByTypeId(typeId: int):
    """
    根据图书类别id 查询图书数量
    """
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute(
            "select count(*) total from t_book where bookTypeId = %s",
            (typeId,),
        )
        return cursor.fetchone() #一条记录
    except Exception as e:
        con.rollback()
        print(e)
        return None
    finally:
        dbUtil.closeCon(con)


def add(book: Book):
    """
    图书添加
    图书实体
    返回执行条数
    """
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute(
            "insert into t_book "
            "(bookName, author, sex, price, bookTypeId, bookDesc) "
            "values (%s, %s, %s, %s, %s, %s)",
            (book.bookName, book.author, book.sex, book.price,
             book.bookTypeId, book.bookDesc),
        )
        # 执行cursor.fetchone游标会向后移动一行
        # 回受影响的行数，即插入操作影响的行数。
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def list(s_book: Book):
    # 根据条件查询图书类别信息 搜索方法
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        #t 表的别名 id 选择的列名
        sql = "select t.id as id,bookName,author,bookTypeName,sex,price,bookDesc from t_book as t,t_booktype as ty where t.bookTypeId = ty.id"
        params = []
        if s_book is not None:
            if s_book.bookName.strip() != '':
                sql += " and t.bookName like %s"
                params.append("%" + s_book.bookName + "%")
            if s_book.author.strip() != '':
                sql += " and t.author like %s"
                params.append("%" + s_book.author + "%")
            if s_book.bookTypeId != -1:
                sql += " and t.bookTypeId like %s"
                params.append("%" + str(s_book.bookTypeId) + "%")
        cursor.execute(sql, params)
        return cursor.fetchall() #取出所有剩余的行
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def update(book: Book):
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute(
            "update t_book set bookName = %s, author = %s, sex = %s, "
            "price = %s, bookTypeId = %s, bookDesc = %s where id = %s",
            (book.bookName, book.author, book.sex, book.price,
             book.bookTypeId, book.bookDesc, book.id),
        )
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


def delete(id):
    con = None
    try:
        con = dbUtil.getCon()
        cursor = con.cursor()
        cursor.execute("delete from t_book where id = %s", (id,))
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)

