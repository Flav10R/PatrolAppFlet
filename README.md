# 🛡️ PatrolApp - Gestión de Rondas

Sistema de gestión para rondas de seguridad desarrollado con **Flet** y **Python**.

## 🚀 Guía de Instalación en una PC nueva

Sigue estos pasos para clonar y ejecutar el proyecto en cualquier computadora:

### 1. Clonar el repositorio
Abre una terminal y ejecuta:
```bash
git clone [https://github.com/Flav10R/PatrolAppFlet.git](https://github.com/Flav10R/PatrolAppFlet.git)
cd PatrolAppFlet

===========================================================
      PATROLAPP - GUÍA DE CONFIGURACIÓN (WINDOWS)
===========================================================

1. CLONAR EL PROYECTO
---------------------
Si es la primera vez en esta PC:
> git clone https://github.com/Flav10R/PatrolAppFlet.git
> cd PatrolAppFlet

Si ya lo habías clonado antes y quieres lo más nuevo:
> git pull origin main


2. CONFIGURAR ENTORNO VIRTUAL (VENV)
------------------------------------
Esto crea una "caja" aislada para que Flet no choque con otras 
versiones de Python en el sistema.

> python -m venv .venv

Para activarlo (debes hacerlo cada vez que abras la terminal):
> .venv\Scripts\activate

*Sabrás que funcionó porque aparecerá (.venv) al inicio de la línea de comandos.


3. INSTALAR DEPENDENCIAS
------------------------
Con el entorno (.venv) activo, instala Flet:
> pip install -r requirements.txt


4. EJECUTAR LA APP
------------------
> python main.py


5. COMANDOS RÁPIDOS DE GIT (PARA NO PERDER CAMBIOS)
---------------------------------------------------
Al terminar de programar, SIEMPRE haz esto para subirlo a la nube:
> git add .
> git commit -m "Descripción de lo que hiciste"
> git push origin main

===========================================================

Si al intentar activar el entorno con .venv\Scripts\activate te sale un error de color rojo que dice algo sobre "la ejecución de scripts está deshabilitada en este sistema", es una medida de seguridad de Windows (PowerShell). Se soluciona rápido corriendo este comando una sola vez en tu terminal como administrador:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser