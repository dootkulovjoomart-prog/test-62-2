creat_task ="""
    CREATE TABLE IF NOT EXISTS shop (
        id INTEGER PRIMARY KEY AUTOINCREMENT ,
        shop_text TEXT 

    
    )
"""

# CRUID - CREATE ,READ,UPDATE,DELETE

insert_shop = "INSERT INTO shop (shop_text) VALUES (?)"
select_shop = "SELECT id , shop_text ,  purchased FROM shop"

select_purchased ="SELECT id , shop_text , purchased FROM shop WHERE purchased = 1"
select_unpurchased = "SELECT id , shop_text , purchased FROM shop WHERE purchased = 0"

update_shop = "UPDATE shop SET shop_text = ? WHERE id = ?"
delete_shop = "DELETE FROM shop WHERE id = ? "