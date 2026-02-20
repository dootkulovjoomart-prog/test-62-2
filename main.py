from db import main_db
import flet as ft

def main(page : ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT
    shop_list = ft.Column()

    sort_type = 'all'


    def load_shop():
        shop_list.controls.clear()
        for shop_id , shop_text , purchased in main_db.get_shop(sort_type):
            shop_list.controls.append(viev_shop(shop_id=shop_id , shop_text=shop_text , purchased = purchased))


    def viev_shop(shop_id , shop_text, purchased=None):
        shop_textfield = ft.TextField(value=shop_text , read_only=True , expand=True)

        checkbox_shop = ft.Checkbox(value=bool(purchased), on_change=lambda e : toogle_shop(shop_id=shop_id , is_purchased= e.control.value))

        def eneble_edit(_):
            if shop_textfield.read_only == True:
                shop_textfield.read_only = False
            else:
                shop_textfield.read_only = True


        def save_shop(_):
            main_db.update_shop(shop_id=shop_id , shop_text_new=shop_textfield.value)
            shop_textfield.read_only=True

        
        def delete_shop(_):
            main_db.delete_shop(shop_id=shop_id)
            shop_list.controls.remove(shop_row)

        save_button = ft.IconButton(icon=ft.Icons.SAVE , icon_color=ft.Colors.BROWN , on_click= save_shop)
        
        delete_shop_button = ft.IconButton(icon=ft.Icons.DELETE ,icon_color=ft.Colors.RED , on_click=delete_shop)

        eneble_edit_button = ft.IconButton(icon=ft.Icons.EDIT ,icon_color=ft.Colors.BLACK , on_click=eneble_edit)

        shop_row = ft.Row([checkbox_shop , shop_textfield ,eneble_edit_button , save_button ,delete_shop_button])
        return shop_row
    

    def toogle_shop(shop_id , is_purchased):
        print(is_purchased)
        main_db.update_shop(shop_id=shop_id , purchased= int(is_purchased))
        print(int(is_purchased))
        load_shop()


    def add_shop(_):
        if text_input.value:
            shop_text= text_input.value
            shop_id= main_db.add_shop(shop_text=shop_text)
            print(f"Список успешно добавлен {shop_text}")
            shop_list.controls.append(viev_shop(shop_id=shop_id ,shop_text=shop_text))

    text_input = ft.TextField(label='Введите список', expand=True , on_submit=add_shop)
    send_button = ft.IconButton(icon=ft.Icons.SEND , icon_color=ft.Colors.GREEN , on_click= add_shop )
    main_object =ft.Row([text_input , send_button])   

    def set_sorted(sorted_value):
        nonlocal sort_type
        sort_type = sorted_value
        load_shop()




    filter_buttons = ft.Row([
        ft.ElevatedButton('Все покупки ' ,on_click=lambda e : set_sorted ('all')),
        ft.ElevatedButton('Купленные товары ',on_click=lambda e : set_sorted('purchased')),
        ft.ElevatedButton('Не купленные ',on_click=lambda e :set_sorted('unpurchased'))

    ], alignment= ft.MainAxisAlignment.SPACE_EVENLY)


    page.add(main_object , filter_buttons , shop_list )
    load_shop()
if __name__== "__main__":
    main_db.init_db()
    ft.run(main)