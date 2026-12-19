import streamlit as st
import pandas as pd
import numpy as np

from libreria_funciones_proyecto1 import calcular_imc
from libreria_clases_proyecto1 import ProyectoInversion

st.set_page_config(
    page_title="Proyecto 1 | Python Fundamentals",
    page_icon="winchesters.png",
    layout="wide"
)

# -----------------------------
# Estado de la aplicación
# -----------------------------
if "movimientos" not in st.session_state:
    st.session_state.movimientos = []

if "productos" not in st.session_state:
    st.session_state.productos = {
        "nombre": np.array([], dtype=str),
        "categoria": np.array([], dtype=str),
        "precio": np.array([], dtype=float),
        "cantidad": np.array([], dtype=int),
        "total": np.array([], dtype=float)
    }

if "historial_salud" not in st.session_state:
    st.session_state.historial_salud = []

if "proyectos" not in st.session_state:
    st.session_state.proyectos = []

# Logo institucional en la barra lateral
st.sidebar.image("DMC.png", width=150)

# Navegación solicitada en el trabajo
pagina = st.sidebar.selectbox(
    "Menú de navegación",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Python Fundamentals | Proyecto Aplicado")


# =============================
# HOME
# =============================
if pagina == "Home":
    st.title("Proyecto Aplicado – Python Fundamentals")
    st.subheader("Especialización en Python for Analytics")
    st.markdown("---")

       # Logos en Home
    st.markdown("<br>", unsafe_allow_html=True)

    espacio1, logo_python, logo_win, espacio2 = st.columns(
    [2, 1, 1, 2]
    )

    with logo_python:
        st.image("Python_logo.png", width=150)

    with logo_win:
        st.image("winchesters.png", width=110)

    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### Datos del estudiante")
        st.write("**Nombre:** Julio Eduardo Motta Huamán")
        st.write("**Módulo:** Python Fundamentals")
        st.write("**Año:** 2026")
        st.write("**Proyecto:** Aplicación interactiva desarrollada con Streamlit")
    with col2:
        st.markdown("### Tecnologías utilizadas")
        st.write("- Python")
        st.write("- Streamlit")
        st.write("- NumPy")
        st.write("- Pandas")
        st.write("- Programación orientada a objetos")

    st.markdown("---")
    st.markdown("### Descripción del proyecto")
    st.write(
        "Esta aplicación integra los fundamentos de programación aprendidos "
        "en el módulo Python Fundamentals. Incluye manejo de listas, arreglos "
        "de NumPy, DataFrames, funciones externas y programación orientada a "
        "objetos mediante una interfaz interactiva."
    )
    st.info("Utiliza el menú lateral para ingresar a cada uno de los cuatro ejercicios.")


# =============================
# EJERCICIO 1: FLUJO DE CAJA
# =============================
elif pagina == "Ejercicio 1":
    st.title("Ejercicio 1 – Flujo de caja con listas")
    st.markdown(
        "Registra ingresos y gastos para conocer el movimiento financiero "
        "y el saldo final."
    )

    with st.form("form_movimiento", clear_on_submit=True):
        concepto = st.text_input("Concepto del movimiento")
        tipo = st.selectbox("Tipo de movimiento", ["Ingreso", "Gasto"])
        valor = st.number_input("Valor (S/)", min_value=0.01, step=1.0, format="%.2f")
        agregar = st.form_submit_button("Agregar movimiento")

        if agregar:
            if concepto.strip():
                st.session_state.movimientos.append({
                    "Concepto": concepto.strip(),
                    "Tipo": tipo,
                    "Valor (S/)": float(valor)
                })
                st.success("Movimiento agregado correctamente.")
            else:
                st.error("Ingresa un concepto para continuar.")

    if st.session_state.movimientos:
        df_movimientos = pd.DataFrame(st.session_state.movimientos)
        ingresos = df_movimientos.loc[
            df_movimientos["Tipo"] == "Ingreso", "Valor (S/)"
        ].sum()
        gastos = df_movimientos.loc[
            df_movimientos["Tipo"] == "Gasto", "Valor (S/)"
        ].sum()
        saldo = ingresos - gastos

        st.markdown("### Movimientos registrados")
        st.dataframe(df_movimientos, use_container_width=True, hide_index=True)

        c1, c2, c3 = st.columns(3)
        c1.metric("Total de ingresos", f"S/ {ingresos:,.2f}")
        c2.metric("Total de gastos", f"S/ {gastos:,.2f}")
        c3.metric("Saldo final", f"S/ {saldo:,.2f}")

        if saldo >= 0:
            st.success("El flujo de caja está a favor.")
        else:
            st.error("El flujo de caja está en contra.")

        if st.button("Limpiar movimientos"):
            st.session_state.movimientos = []
            st.rerun()
    else:
        st.info("Todavía no hay movimientos registrados.")


# =============================
# EJERCICIO 2: NUMPY Y DATAFRAME
# =============================
elif pagina == "Ejercicio 2":
    st.title("Ejercicio 2 – Registro con NumPy y DataFrame")
    st.markdown(
        "Registra productos, su categoría, precio y cantidad. "
        "El total se calcula automáticamente y los datos se almacenan en arrays de NumPy."
    )

    with st.form("form_producto", clear_on_submit=True):
        nombre = st.text_input("Nombre del producto")
        categoria = st.selectbox(
            "Categoría", ["Tecnología", "Accesorios", "Oficina", "Otros"]
        )
        c1, c2 = st.columns(2)
        precio = c1.number_input("Precio unitario (S/)", min_value=0.01, step=1.0)
        cantidad = c2.number_input("Cantidad", min_value=1, step=1)
        agregar_producto = st.form_submit_button("Agregar producto")

        if agregar_producto:
            if nombre.strip():
                total = float(precio) * int(cantidad)
                datos = st.session_state.productos
                st.session_state.productos = {
                    "nombre": np.append(datos["nombre"], nombre.strip()),
                    "categoria": np.append(datos["categoria"], categoria),
                    "precio": np.append(datos["precio"], float(precio)),
                    "cantidad": np.append(datos["cantidad"], int(cantidad)),
                    "total": np.append(datos["total"], total)
                }
                st.success("Producto agregado correctamente.")
            else:
                st.error("Ingresa el nombre del producto.")

    datos = st.session_state.productos
    if len(datos["nombre"]) > 0:
        df_productos = pd.DataFrame(datos)
        df_productos.columns = [
            "Producto", "Categoría", "Precio (S/)", "Cantidad", "Total (S/)"
        ]
        st.markdown("### Productos registrados")
        st.dataframe(df_productos, use_container_width=True, hide_index=True)

        st.metric(
            "Valor total registrado",
            f"S/ {df_productos['Total (S/)'].sum():,.2f}"
        )

        # EDITAR PRODUCTOS
        st.markdown("### Editar producto")

        indice = st.selectbox(
            "Selecciona el producto que deseas editar",
            range(len(datos["nombre"])),
            format_func=lambda i: datos["nombre"][i],
            key="seleccionar_producto_editar"
        )

        categorias = ["Tecnología", "Accesorios", "Oficina", "Otros"]

        with st.form("form_editar_producto"):
            nuevo_nombre = st.text_input(
                "Nombre del producto",
                value=str(datos["nombre"][indice])
            )

            nueva_categoria = st.selectbox(
                "Categoría",
                categorias,
                index=categorias.index(datos["categoria"][indice])
            )

            c1, c2 = st.columns(2)

            nuevo_precio = c1.number_input(
                "Precio unitario (S/)",
                min_value=0.01,
                value=float(datos["precio"][indice]),
                step=1.0
            )

            nueva_cantidad = c2.number_input(
                "Cantidad",
                min_value=1,
                value=int(datos["cantidad"][indice]),
                step=1
            )

            guardar = st.form_submit_button("Guardar cambios")

        if guardar:
            if nuevo_nombre.strip():
                datos["nombre"][indice] = nuevo_nombre.strip()
                datos["categoria"][indice] = nueva_categoria
                datos["precio"][indice] = float(nuevo_precio)
                datos["cantidad"][indice] = int(nueva_cantidad)
                datos["total"][indice] = float(nuevo_precio) * int(nueva_cantidad)

                st.session_state.productos = datos

                st.success("Producto actualizado correctamente.")
                st.rerun()
            else:
                st.error("El nombre del producto no puede estar vacío.")

        if st.button("Limpiar productos"):
            st.session_state.productos = {
                "nombre": np.array([], dtype=str),
                "categoria": np.array([], dtype=str),
                "precio": np.array([], dtype=float),
                "cantidad": np.array([], dtype=int),
                "total": np.array([], dtype=float)
            }
            st.rerun()

    else:
        st.info("Todavía no hay productos registrados.")



# =============================
# EJERCICIO 3: SALUD - FUNCIÓN
# =============================
elif pagina == "Ejercicio 3":
    st.title("Ejercicio 3 – Salud: cálculo del IMC")
    st.markdown(
        "Este módulo utiliza la función **calcular_imc()**, importada desde "
        "`libreria_funciones_proyecto1.py`. Ingresa los datos para calcular "
        "el Índice de Masa Corporal."
    )

    # Mantener el último resultado en la sesión
    if "ultimo_resultado_imc" not in st.session_state:
        st.session_state.ultimo_resultado_imc = None

    with st.form("form_imc", clear_on_submit=False):
        nombre_paciente = st.text_input("Nombre del paciente")

        c1, c2 = st.columns(2)

        peso = c1.number_input(
            "Peso (kg)",
            min_value=0.1,
            value=70.0,
            step=0.5
        )

        altura = c2.number_input(
            "Altura (m)",
            min_value=0.1,
            value=1.70,
            step=0.01,
            format="%.2f"
        )

        ejecutar_imc = st.form_submit_button("Calcular IMC")

    if ejecutar_imc:
        if not nombre_paciente.strip():
            st.error("Ingresa el nombre del paciente.")
        else:
            try:
                resultado = calcular_imc(float(peso), float(altura))

                registro = {
                    "Paciente": nombre_paciente.strip(),
                    "Peso (kg)": float(peso),
                    "Altura (m)": float(altura),
                    "IMC": resultado["imc"],
                    "Clasificación": resultado["clasificacion"]
                }

                st.session_state.historial_salud.append(registro)
                st.session_state.ultimo_resultado_imc = registro

                st.success("Cálculo realizado correctamente.")

            except ValueError as error:
                st.error(str(error))

    # Mostrar último resultado
    if st.session_state.ultimo_resultado_imc:
        ultimo = st.session_state.ultimo_resultado_imc

        st.metric(
            "Índice de Masa Corporal (IMC)",
            ultimo["IMC"]
        )

        st.write("**Paciente:**", ultimo["Paciente"])
        st.write("**Clasificación:**", ultimo["Clasificación"])

    # Mostrar histórico
    if st.session_state.historial_salud:
        st.markdown("### Histórico de resultados")

        st.dataframe(
            pd.DataFrame(st.session_state.historial_salud),
            use_container_width=True,
            hide_index=True
        )

        if st.button("Limpiar histórico de salud"):
            st.session_state.historial_salud = []
            st.session_state.ultimo_resultado_imc = None
            st.rerun()


# =============================
# EJERCICIO 4: FINANZAS - CLASE Y CRUD
# =============================
elif pagina == "Ejercicio 4":
    st.title("Ejercicio 4 – Finanzas: proyectos de inversión")
    st.markdown(
        "Este módulo utiliza la clase **ProyectoInversion**, importada desde "
        "`libreria_clases_proyecto1.py`. Permite crear, consultar, actualizar "
        "y eliminar proyectos de inversión."
    )

    st.markdown("### Crear un proyecto")
    with st.form("form_proyecto", clear_on_submit=True):
        nombre_proyecto = st.text_input("Nombre del proyecto")
        inversion = st.number_input("Inversión inicial (S/)", min_value=0.01, step=100.0)
        tasa = st.number_input("Tasa de descuento anual (%)", min_value=0.0, max_value=100.0, value=10.0, step=0.5)
        flujos_texto = st.text_input(
            "Flujos de efectivo por periodo (separados por comas)",
            placeholder="Ejemplo: 5000, 6000, 7000"
        )
        crear = st.form_submit_button("Crear proyecto")

        if crear:
            try:
                if not nombre_proyecto.strip():
                    raise ValueError("Ingresa el nombre del proyecto.")
                flujos = [float(x.strip()) for x in flujos_texto.split(",") if x.strip()]
                if not flujos:
                    raise ValueError("Ingresa al menos un flujo de efectivo.")

                objeto = ProyectoInversion(
                    nombre_proyecto.strip(),
                    float(inversion),
                    flujos,
                    float(tasa)
                )
                st.session_state.proyectos.append({
                    "nombre": nombre_proyecto.strip(),
                    "inversion": float(inversion),
                    "flujos": flujos,
                    "tasa": float(tasa),
                    "objeto": objeto
                })
                st.success("Proyecto creado correctamente.")
            except ValueError as error:
                st.error(f"No se pudo crear el proyecto: {error}")

    st.markdown("---")
    st.markdown("### Consultar proyectos")
    if st.session_state.proyectos:
        filas = []
        for proyecto in st.session_state.proyectos:
            resultado = proyecto["objeto"].resumen()
            filas.append({
                "Proyecto": resultado["proyecto"],
                "Inversión inicial (S/)": proyecto["inversion"],
                "Flujos (S/)": ", ".join(map(str, proyecto["flujos"])),
                "Tasa (%)": proyecto["tasa"],
                "VPN (S/)": resultado["vpn"],
                "ROI (%)": resultado["roi_pct"],
                "Payback (años)": resultado["payback_anios"],
                "Decisión": resultado["decision"]
            })
        st.dataframe(pd.DataFrame(filas), use_container_width=True, hide_index=True)

        nombres = [p["nombre"] for p in st.session_state.proyectos]
        indice = st.selectbox(
            "Selecciona el proyecto que deseas gestionar",
            range(len(nombres)),
            format_func=lambda i: nombres[i]
        )

        st.markdown("### Actualizar proyecto")
        actual = st.session_state.proyectos[indice]
        with st.form("form_actualizar"):
            nuevo_nombre = st.text_input("Nombre", value=actual["nombre"])
            nueva_inversion = st.number_input(
                "Nueva inversión inicial (S/)", min_value=0.01,
                value=float(actual["inversion"]), step=100.0, key="edit_inversion"
            )
            nueva_tasa = st.number_input(
                "Nueva tasa de descuento (%)", min_value=0.0, max_value=100.0,
                value=float(actual["tasa"]), step=0.5, key="edit_tasa"
            )
            nuevos_flujos = st.text_input(
                "Nuevos flujos separados por comas",
                value=", ".join(map(str, actual["flujos"])),
                key="edit_flujos"
            )
            actualizar = st.form_submit_button("Guardar actualización")

            if actualizar:
                try:
                    flujos_nuevos = [
                        float(x.strip()) for x in nuevos_flujos.split(",") if x.strip()
                    ]
                    if not nuevo_nombre.strip() or not flujos_nuevos:
                        raise ValueError("Completa el nombre y al menos un flujo.")
                    objeto_nuevo = ProyectoInversion(
                        nuevo_nombre.strip(), float(nueva_inversion),
                        flujos_nuevos, float(nueva_tasa)
                    )
                    st.session_state.proyectos[indice] = {
                        "nombre": nuevo_nombre.strip(),
                        "inversion": float(nueva_inversion),
                        "flujos": flujos_nuevos,
                        "tasa": float(nueva_tasa),
                        "objeto": objeto_nuevo
                    }
                    st.success("Proyecto actualizado correctamente.")
                    st.rerun()
                except ValueError as error:
                    st.error(f"No se pudo actualizar: {error}")

        st.markdown("### Eliminar proyecto")
        confirmar = st.checkbox("Confirmo que deseo eliminar el proyecto seleccionado")
        if st.button("Eliminar proyecto", disabled=not confirmar):
            st.session_state.proyectos.pop(indice)
            st.success("Proyecto eliminado correctamente.")
            st.rerun()
    else:
        st.info("Aún no hay proyectos registrados. Crea el primero en el formulario superior.")

st.sidebar.markdown("---")
st.sidebar.caption("Desarrollado como parte del Módulo 1 – Python Fundamentals")
