import flet as ft
from database import (
    guardar_nuevo_guardia, obtener_guardias, borrar_guardia, actualizar_guardia,
    guardar_nueva_sonda, obtener_sondas, borrar_sonda, actualizar_sonda
)

# --- SECCIÓN DE GUARDIAS ---
def vista_guardias():
    editando_id = [None]
    campo_nombre = ft.TextField(label="Nombre Completo", icon=ft.Icons.PERSON_ADD)
    campo_tag = ft.TextField(label="ID Tag Asociado", icon=ft.Icons.CONTACTLESS)
    
    #btn_guardar = ft.FilledButton(text="Guardar Guardia", icon=ft.Icons.SAVE)
    btn_guardar = ft.FilledButton("Guardar Guardia", icon=ft.Icons.SAVE)
    tabla_datos = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Tag ID")),
            ft.DataColumn(ft.Text("Acciones")),
        ],
        rows=[]
    )

    def actualizar_tabla():
        registros = obtener_guardias()
        nuevas_filas = []
        for r in registros:
            nuevas_filas.append(
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text(r[1])),
                    ft.DataCell(ft.Text(r[2])),
                    ft.DataCell(
                        ft.Row([
                            ft.IconButton(
                                icon=ft.Icons.EDIT_NOTE, 
                                icon_color="blue",
                                on_click=lambda e, id_g=r[0], n=r[1], t=r[2]: cargar_datos_editar(e, id_g, n, t)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE, 
                                icon_color="red", 
                                on_click=lambda e, id_b=r[0]: eliminar_y_actualizar(e, id_b)
                            ),
                        ])
                    ),
                ])
            )
        tabla_datos.rows = nuevas_filas

    def cargar_datos_editar(e, id_g, nombre, tag):
        editando_id[0] = id_g
        campo_nombre.value = nombre
        campo_tag.value = tag
        btn_guardar.text = "Actualizar Cambios"
        btn_guardar.bgcolor = "orange"
        e.page.update()

    def eliminar_y_actualizar(e, id_borrar):
        borrar_guardia(id_borrar)
        actualizar_tabla()
        e.page.update()

    def guardar_click(e):
        if not campo_nombre.value: return
        if editando_id[0] is None:
            guardar_nuevo_guardia(campo_nombre.value, campo_tag.value)
        else:
            actualizar_guardia(editando_id[0], campo_nombre.value, campo_tag.value)
            editando_id[0] = None
            btn_guardar.text = "Guardar Guardia"
            btn_guardar.bgcolor = None
        
        campo_nombre.value = ""
        campo_tag.value = ""
        actualizar_tabla()
        e.page.update()

    btn_guardar.on_click = guardar_click
    actualizar_tabla()

    return ft.Column([
        ft.Text("Registro de Guardias", size=25, weight="bold"),
        ft.Divider(color="blue"),
        campo_nombre, campo_tag, btn_guardar,
        ft.Divider(),
        tabla_datos
    ], scroll=ft.ScrollMode.AUTO, expand=True)


# --- SECCIÓN DE SONDAS ---
def vista_sondas():
    editando_id = [None]
    campo_serial = ft.TextField(label="Número de Serie (S/N)", icon=ft.Icons.QR_CODE)
    campo_alias = ft.TextField(label="Alias / Ubicación", icon=ft.Icons.SETTINGS_INPUT_ANTENNA)
    
    #btn_guardar = ft.FilledButton(text="Registrar Sonda", icon=ft.Icons.SAVE)
    btn_guardar = ft.FilledButton("Registrar Sonda", icon=ft.Icons.SAVE)
    
    tabla_sondas = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Serial")),
            ft.DataColumn(ft.Text("Alias")),
            ft.DataColumn(ft.Text("Acciones")),
        ],
        rows=[]
    )

    def actualizar_tabla():
        registros = obtener_sondas()
        nuevas_filas = []
        for r in registros:
            nuevas_filas.append(
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text(r[1])),
                    ft.DataCell(ft.Text(r[2])),
                    ft.DataCell(
                        ft.Row([
                            ft.IconButton(
                                icon=ft.Icons.EDIT_NOTE, 
                                icon_color="green",
                                on_click=lambda e, id_s=r[0], s=r[1], a=r[2]: cargar_datos_editar(e, id_s, s, a)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE, 
                                icon_color="red", 
                                on_click=lambda e, id_b=r[0]: eliminar_y_actualizar(e, id_b)
                            ),
                        ])
                    ),
                ])
            )
        tabla_sondas.rows = nuevas_filas

    def cargar_datos_editar(e, id_s, serial, alias):
        editando_id[0] = id_s
        campo_serial.value = serial
        campo_alias.value = alias
        btn_guardar.text = "Actualizar Sonda"
        btn_guardar.bgcolor = "orange"
        e.page.update()

    def eliminar_y_actualizar(e, id_borrar):
        borrar_sonda(id_borrar)
        actualizar_tabla()
        e.page.update()

    def guardar_click(e):
        if not campo_serial.value: return
        if editando_id[0] is None:
            guardar_nueva_sonda(campo_serial.value, campo_alias.value)
        else:
            actualizar_sonda(editando_id[0], campo_serial.value, campo_alias.value)
            editando_id[0] = None
            btn_guardar.text = "Registrar Sonda"
            btn_guardar.bgcolor = None
        
        campo_serial.value = ""
        campo_alias.value = ""
        actualizar_tabla()
        e.page.update()

    btn_guardar.on_click = guardar_click
    actualizar_tabla()

    return ft.Column([
        ft.Text("Gestión de Sondas", size=25, weight="bold"),
        ft.Divider(color="green"),
        campo_serial, campo_alias, btn_guardar,
        ft.Divider(),
        tabla_sondas
    ], scroll=ft.ScrollMode.AUTO, expand=True)