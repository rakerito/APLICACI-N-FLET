import flet as ft
from app.styles.estilos import Colors, Textos, Inputs, Buttons, Card
from app.components.popup import show_popup

def home_view(page: ft.Page):
    titulo = ft.Text("Registro de Producto", style=Textos.H1)
    
    # Inputs basados en tu configuración
    nombre_producto = ft.TextField(label="Nombre del producto", **Inputs.INPUT_PRIMARY)
    precio_producto = ft.TextField(label="Precio", **Inputs.INPUT_PRIMARY)
    cantidad_producto = ft.TextField(label="Cantidad", **Inputs.INPUT_PRIMARY)

    async def on_click(e):
        # Validamos que los campos no estén vacíos y sean numéricos donde corresponde
        try:
            producto = nombre_producto.value if nombre_producto.value else "Desconocido"
            precio = float(precio_producto.value)
            cantidad = int(cantidad_producto.value)
            total = precio * cantidad
            
            # Formateamos el mensaje usando saltos de línea permitidos por ft.Text
            mensaje = f"Producto: {producto}\nPrecio: ${precio}\nCantidad: {cantidad}\nTotal: ${total}"
            
            # Usamos tu función show_popup para mostrar el resultado en una ventana
            await show_popup(
                page=page, 
                title="Resumen del Producto", 
                message=mensaje, 
                bgcolor=Colors.PRIMARY
            )
            
        except ValueError:
            # En caso de que el usuario meta texto en precio o cantidad, mostramos un error
            await show_popup(
                page=page, 
                title="Error", 
                message="Asegúrese de ingresar números válidos en Precio y Cantidad.", 
                bgcolor=Colors.DANGER
            )

    btn = ft.Button(
        "Calcular y Mostrar", 
        style=Buttons.BUTTON_PRIMARY, 
        on_click=on_click
    )
    
    columna = ft.Column(
        controls=[titulo, nombre_producto, precio_producto, cantidad_producto, btn],
        spacing=16 
    )
    
    card = ft.Container(content=columna, **Card.tarjeta)

    return ft.Container(
        padding=10,
        alignment=ft.Alignment(0, 0), 
        content=card
    )