import sqlite3
from config import path_db
from db import queries

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.creat_task)
    conn.commit()
    conn.close()

def add_shop(shop_text):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_shop ,(shop_text,))
    conn.commit()
    shop_id= cursor.lastrowid
    conn.close()
    return shop_id
    


def get_shop(sort_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if sort_type  == 'all':
        cursor.execute(queries.select_shop)
    elif sort_type == 'purchased':
        cursor.execute(queries.select_purchased)
    elif sort_type == 'unpurchased':
        cursor.execute(queries.select_unpurchased)

    tasks = cursor.fetchall()
    conn.close()
    return tasks
    

def update_shop(shop_id ,shop_text_new = None,  purchased = None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    if shop_text_new is not None:
        cursor.execute(queries.update_shop ,(shop_text_new , shop_id ))
    elif purchased is not None:
        cursor.execute('UPDATE shop SET purchased= ?  WHERE id = ?' , (purchased,shop_id ))
    conn.commit()
    conn.close()

def delete_shop(shop_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_shop, (shop_id , ))
    conn.commit()
    conn.close()
