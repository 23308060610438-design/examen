import flet as ft

def main(page: ft.Page):

    page.title = "Examen Final - Registro de Participantes"
    page.padding = 20

    titulo = ft.Text(
        value="Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(label="Nombre completo")

    correo = ft.TextField(label="Correo electrónico")

    taller = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas"),
        ]
    )

    pago = ft.RadioGroup(
        value="Pago completo",
        content=ft.Row(
            controls=[
                ft.Radio(value="Pago completo", label="Pago completo"),
                ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
            ]
        )
    )

    portatil = ft.Checkbox(
        label="Requiere computadora portátil",
        value=False
    )

    nivel = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        label="Nivel: {value}",
        value=1
    )

    resumen = ft.Text(
        value="",
        size=16,
        color=ft.Colors.BLUE_900
    )

    def mostrar_ficha(e):

        requiere = "Sí" if portatil.value else "No"

        resumen.value = (
            "--- FICHA DEL PARTICIPANTE ---\n\n"
            f"Nombre: {nombre.value}\n\n"
            f"Email: {correo.value}\n\n"
            f"Taller: {taller.value}\n\n"
            f"Pago: {pago.value}\n\n"
            f"Requiere Portátil: {requiere}\n\n"
            f"Nivel de Experiencia: {int(nivel.value)}\n\n"
            "--- Gracias por su registro ---"
        )

        page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.Colors.GREEN_400,
        on_click=mostrar_ficha
    )

    page.add(
        ft.Column(
            controls=[
                ft.Row(
                    [titulo],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                nombre,
                correo,
                taller,
                ft.Text("Modalidad de pago:"),
                pago,
                portatil,
                ft.Text("Nivel de experiencia en programación"),
                nivel,
                ft.Row(
                    [boton],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                ft.Divider(),
                resumen
            ],
            spacing=15
        )
    )

ft.app(target=main)