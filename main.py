import flet as ft
from dashboard import vista_guardias, vista_sondas

def main(page: ft.Page):
    page.title = "PatrolApp - Gestión de Rondas"
    page.theme_mode = ft.ThemeMode.LIGHT
    
    # Configuramos el tamaño inicial
    page.window.width = 1000
    page.window.height = 700

    # --- Diálogo de Confirmación ---
    def cerrar_definitivo(e):
        # Usamos la recomendación que encontraste
        # destroy() cierra el proceso completamente
        page.window.destroy() 

    def cancelar_salida(e):
        confirm_dialog.open = False
        page.update()

    confirm_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Confirmar Salida"),
        content=ft.Text("¿Realmente desea cerrar la aplicación?"),
        actions=[
            ft.Button("Sí, salir", on_click=cerrar_definitivo, bgcolor="red", color="white"),
            ft.OutlinedButton("No, volver", on_click=cancelar_salida),
        ],
    )

    def mostrar_confirmacion(e):
        page.dialog = confirm_dialog
        confirm_dialog.open = True
        page.update()

    # --- Navegación y Contenedor ---
    contenedor_principal = ft.Container(expand=True, padding=20)
    contenedor_principal.content = vista_sondas()

    def cambiar_vista(e):
        opciones = {0: vista_sondas, 1: vista_guardias}
        nueva_vista = opciones.get(e.control.selected_index)
        if nueva_vista:
            contenedor_principal.content = nueva_vista()
        page.update()

    menu_lateral = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        destinations=[
            ft.NavigationRailDestination(icon=ft.Icons.CONNECT_WITHOUT_CONTACT, label="Sondas"),
            ft.NavigationRailDestination(icon=ft.Icons.PEOPLE, label="Guardias"),
        ],
        on_change=cambiar_vista,
        trailing=ft.Column(
            [
                ft.IconButton(icon=ft.Icons.LOGOUT, icon_color="red", on_click=mostrar_confirmacion),
                ft.Text("Salir", size=12, color="red")
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    page.add(
        ft.Row([menu_lateral, ft.VerticalDivider(width=1), contenedor_principal], expand=True)
    )

if __name__ == "__main__":
    # Usamos run en lugar de app para evitar el aviso de Deprecation
    ft.run(main)