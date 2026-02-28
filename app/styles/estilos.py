import flet as ft

class Colors:
    BG="#C1D3DB"
    CARD="#5B94A1"
    BORDER="#2B6777"
    TEXT="#2B6777"
    PRIMARY="#2B6777"
    SUCESS="#5B94A1"
    INFO="#C1D3DB"
    DANGER="#B23A48"
    WHITE="#FFFFFF"
    BLACK="#000000"

class Textos:
    H1=ft.TextStyle(size=26, weight=ft.FontWeight.W_300,font_family="san_serif", color=Colors.TEXT)
    H2=ft.TextStyle(size=20, weight=ft.FontWeight.W_700,font_family="san_serif", color=Colors.TEXT)
    H3=ft.TextStyle(size=14, weight=ft.FontWeight.W_500,font_family="san_serif", color=Colors.TEXT)
    text=ft.TextStyle(size=12, weight=ft.FontWeight.W_400,font_family="san_serif", color=Colors.TEXT)

class Inputs:
    INPUT_PRIMARY={
        "border_color": Colors.BORDER,
        "focused_border_color": Colors.PRIMARY,
        "cursor_color": Colors.PRIMARY,
        "width": 500,
        "text_style": ft.TextStyle(Textos.text),
        "label_style": ft.TextStyle(Textos.text),
        "bgcolor": Colors.BG,
    }

class Buttons:
    BUTTON_PRIMARY=ft.ButtonStyle(bgcolor=Colors.PRIMARY, color=Colors.WHITE,padding=10, shape=ft.RoundedRectangleBorder(radius=10))
    BUTTON_SUCCESS=ft.ButtonStyle(bgcolor=Colors.SUCESS, color=Colors.WHITE,padding=10, shape=ft.RoundedRectangleBorder(radius=10))
    BUTTON_DANGER=ft.ButtonStyle(bgcolor=Colors.DANGER, color=Colors.WHITE,padding=10, shape=ft.RoundedRectangleBorder(radius=10))

class Card:
    tarjeta={
        "width": 600,
        "padding": 16,
        "border_radius": 12,
        "bgcolor": Colors.BG,
        "border": ft.Border.all(2, Colors.BORDER),
    }