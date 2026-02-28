import flet as ft
from app.home import home_view

def main(page: ft.Page):
    # Título de la ventana
    page.title = "Calculadora de Productos"
    
    # Permitir scroll si el contenido excede el tamaño de la ventana
    page.scroll = ft.ScrollMode.ADAPTIVE
    
    # Agregar la vista principal a la página
    page.add(home_view(page))

if __name__ == "__main__":
    # Arrancamos la app
    ft.run(main)