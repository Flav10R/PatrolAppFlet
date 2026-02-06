import sqlite3

def inicializar_db():
    conexion = sqlite3.connect("patrol_app.db")
    cursor = conexion.cursor()
    
    # Tabla de Guardias
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS guardias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            tag_id TEXT NOT NULL UNIQUE
        )
    """)
    
    # Tabla de Sondas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sondas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            serial TEXT NOT NULL UNIQUE,
            alias TEXT
        )
    """)
    
    conexion.commit()
    conexion.close()

def guardar_nuevo_guardia(nombre, tag):
    try:
        conexion = sqlite3.connect("patrol_app.db")
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO guardias (nombre, tag_id) VALUES (?, ?)", (nombre, tag))
        conexion.commit()
        conexion.close()
        return True
    except Exception as e:
        print(f"Error al guardar: {e}")
        return False

# Inicializamos al importar para asegurar que las tablas existan
inicializar_db()

import sqlite3

#  funciones abm

def obtener_guardias():
    conexion = sqlite3.connect("patrol_app.db")
    cursor = conexion.cursor()
    # Ahora pedimos también el ID
    cursor.execute("SELECT id, nombre, tag_id FROM guardias ORDER BY id DESC")
    datos = cursor.fetchall()
    conexion.close()
    return datos

def borrar_guardia(id_guardia):
    conexion = sqlite3.connect("patrol_app.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM guardias WHERE id = ?", (id_guardia,))
    conexion.commit()
    conexion.close()

def guardar_nueva_sonda(serial, alias):
    try:
        conexion = sqlite3.connect("patrol_app.db")
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO sondas (serial, alias) VALUES (?, ?)", (serial, alias))
        conexion.commit()
        conexion.close()
        return True
    except:
        return False

def obtener_sondas():
    conexion = sqlite3.connect("patrol_app.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT id, serial, alias FROM sondas ORDER BY id DESC")
    datos = cursor.fetchall()
    conexion.close()
    return datos

def borrar_sonda(id_sonda):
    conexion = sqlite3.connect("patrol_app.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM sondas WHERE id = ?", (id_sonda,))
    conexion.commit()
    conexion.close()

def actualizar_guardia(id_g, nombre, tag):
    conn = sqlite3.connect("patrol_app.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE guardias SET nombre=?, tag_id=? WHERE id=?", (nombre, tag, id_g))
    conn.commit()
    conn.close()

def actualizar_sonda(id_s, serial, alias):
    conn = sqlite3.connect("patrol_app.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE sondas SET serial=?, alias=? WHERE id=?", (serial, alias, id_s))
    conn.commit()
    conn.close()    

    