# 根据图书类别ID查询图书数量
from pythonProject.BookModel import Book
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
        cursor.execute(f"select count(*) total from t_book where bookTypeId = {typeId}")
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
            f"insert into t_book values (null,'{book.bookName}','{book.author}','{book.sex}','{book.price}','{book.bookTypeId}','{book.bookDesc}')")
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
        sql =  "select t.id as id,bookName,author,bookTypeName,sex,price,bookDesc from t_book as t,t_booktype as ty where t.bookTypeId = ty.id"
        if s_book != None:
            if s_book.bookName.strip() != '':
                sql += " and t.bookName like '%" + s_book.bookName + "%' " #追加条件 %任意字符
            if s_book.author.strip() != '':
                sql += " and t.author like '%" + s_book.author + "%' "
            if s_book.bookTypeId != -1:
                sql += " and t.bookTypeId like '%" + str(s_book.bookTypeId) + "%' "
        cursor.execute(sql)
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
            f"update t_book set bookName = '{book.bookName}',author = '{book.author}',sex = '{book.sex}',price = '{book.price}',bookTypeId = {book.bookTypeId},bookDesc = '{book.bookDesc}'where id = {book.id}")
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
        cursor.execute(f"delete from t_book where id = {id}")
        return cursor.rowcount
    except Exception as e:
        con.rollback()
        print(e)
        return 0
    finally:
        dbUtil.closeCon(con)


