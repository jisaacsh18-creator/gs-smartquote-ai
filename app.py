import streamlit as st

# Configuración general de la aplicación web
st.set_page_config(
    page_title="GS SEGUROS | Asistente IA",
    page_icon="🛡️",
    layout="centered"
)

# Encabezado principal con marca
st.title("GS SEGUROS — Asistente Inteligente de Seguros")
st.caption("Diagnóstico rápido de coberturas y pre-evaluación de siniestros | @gsseguros2005")

st.divider()

# Selector de modo operativo
modo = st.radio(
    "¿Qué necesitas hoy?",
    ["Cotizar / Recomendar una cobertura", "Reportar un siniestro"],
    horizontal=True
)

# Entrada de texto en lenguaje natural
texto = st.text_area(
    "Cuéntanos tu caso en pocas líneas:",
    placeholder="Ej: Necesito asegurar mercadería que voy a importar desde Miami y equipos de mi oficina...",
    height=120
)

# Botón de análisis
if st.button("Analizar con IA", type="primary"):
    # Estructura IF: validación de longitud mínima de entrada
    if not texto or len(texto.strip()) < 10:
        st.warning("Por favor describe un poco más tu caso (mínimo 10 caracteres).")
    else:
        t = texto.lower()
        recomendaciones = []
        faltantes = []
        prioridad = "MEDIA (Revisión estándar)"

        # Catálogo real de ramos de GS SEGUROS
        ramos = {
            "Vehículos Livianos y Pesados": [
                "auto", "carro", "camioneta", "camión", "camion",
                "choque", "vehículo", "vehiculo", "moto", "furgoneta"
            ],
            "Transporte Interno y de Importaciones": [
                "importación", "importacion", "carga", "mercadería",
                "mercaderia", "contenedor", "aduana", "transporte", "envío", "envio"
            ],
            "Equipo Electrónico": [
                "computadora", "laptop", "servidor", "equipo",
                "electrónico", "electronico", "oficina", "maquinaria", "celular"
            ],
            "Incendio y Aliados": [
                "incendio", "fuego", "inundación", "inundacion",
                "terremoto", "local", "bodega", "casa", "departamento"
            ],
            "Robo y Asalto": [
                "robo", "asalto", "hurto", "ladrones", "seguridad", "robaron"
            ],
            "Salud y Accidentes Personales": [
                "salud", "médico", "medico", "hospital",
                "accidente", "herido", "lesión", "lesion", "emergencia"
            ],
            "Responsabilidad Civil": [
                "terceros", "demanda", "daños a terceros", "responsabilidad"
            ],
            "Fianzas y Pólizas Aduaneras": [
                "fianza", "garantía", "garantia", "contrato",
                "aduanera", "licitación", "licitacion"
            ]
        }

        # Estructura FOR: recorrido de ramos y palabras clave
        for cobertura, palabras in ramos.items():
            for p in palabras:
                if p in t:
                    recomendaciones.append(cobertura)
                    break

        if not recomendaciones:
            recomendaciones.append("Asesoría Integral Personalizada (revisión con un ejecutivo)")

        # Evaluación de prioridad y datos faltantes para siniestros
        if modo == "Reportar un siniestro":
            if any(k in t for k in ["herido", "hospital", "incendio", "robo", "asalto"]):
                prioridad = "ALTA (Atención inmediata)"

            campos_clave = {
                "Fecha del incidente": [
                    "ayer", "hoy", "lunes", "martes", "miércoles",
                    "jueves", "viernes", "sábado", "domingo", "fecha"
                ],
                "Número de póliza o placa": ["póliza", "poliza", "placa"],
                "Ubicación exacta": [
                    "av.", "avenida", "calle", "quito", "cumbayá",
                    "guayaquil", "sector", "bodega", "dirección", "direccion"
                ]
            }
            for campo, pistas in campos_clave.items():
                if not any(p in t for p in pistas):
                    faltantes.append(campo)

        # Resultados en pantalla
        st.success("Análisis completado")
        st.write("**Coberturas de GS SEGUROS que aplican a tu caso:**")
        for r in recomendaciones:
            st.markdown(f"- **{r}**")

        if modo == "Reportar un siniestro":
            if "ALTA" in prioridad:
                st.error(f"**Prioridad estimada:** {prioridad}")
            else:
                st.info(f"**Prioridad estimada:** {prioridad}")

            if faltantes:
                st.warning(
                    "**Datos sugeridos para agilizar tu trámite:** "
                    + ", ".join(faltantes)
                )

        # Llamado a la acción comercial
        st.divider()
        st.markdown(
            "**¿Quieres recibir una cotización personalizada o seguimiento?**  \n"
            "Escríbenos a **informacion-gs@gsseguros.com.ec** o por Instagram en **@gsseguros2005**."
        )
