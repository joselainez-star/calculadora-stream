import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

# Configuración de la página
st.set_page_config(
    page_title="Calculadora Financiera Universitaria",
    page_icon="💰",
    layout="wide"
)

# Título principal
st.title("🧮 Calculadora Inteligente - Planificador Financiero Universitario")
st.markdown("### Optimiza tus finanzas durante la vida universitaria")
st.markdown("---")

# Inicializar session state para historial
if 'historial' not in st.session_state:
    st.session_state.historial = []

# Sidebar con información útil
with st.sidebar:
    st.header("📊 Información Útil")
    st.info("""
    **Recomendaciones:**
    - Ahorra al menos 10% de tus ingresos
    - Limita gastos no esenciales al 30%
    - Prioriza gastos académicos
    """)
    
    st.header("💡 Consejos de Ahorro")
    st.write("""
    1. Prepara lunch en casa
    2. Usa transporte público
    3. Compra libros usados
    4. Aprovecha descuentos estudiantiles
    """)
    
    # Mostrar historial de cálculos
    if st.session_state.historial:
        st.header("📅 Historial")
        for i, calc in enumerate(st.session_state.historial[-3:], 1):
            st.write(f"{i}. {calc['fecha']}: ${calc['saldo_final']:.2f}")

# FORMULARIO PRINCIPAL con st.form
with st.form("formulario_financiero"):
    st.header("📝 Ingresa tus datos financieros")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💰 Ingresos Mensuales")
        
        ingreso_trabajo = st.number_input(
            "Trabajo/Prácticas",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Ingresos por trabajo o prácticas profesionales"
        )
        
        ingreso_familia = st.number_input(
            "Apoyo Familiar",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Apoyo económico de familiares"
        )
        
        ingreso_beca = st.number_input(
            "Becas/Subsidios",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Becas o subsidios estudiantiles"
        )
        
        otros_ingresos = st.number_input(
            "Otros Ingresos",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Otros ingresos adicionales"
        )
    
    with col2:
        st.subheader("💸 Gastos Mensuales")
        
        gasto_matricula = st.number_input(
            "Matrícula/Colegiatura",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Gastos de matrícula mensual"
        )
        
        gasto_materiales = st.number_input(
            "Materiales Académicos",
            min_value=0.0,
            value=0.0,
            step=50.0,
            help="Libros, fotocopias, materiales"
        )
        
        gasto_transporte = st.number_input(
            "Transporte",
            min_value=0.0,
            value=0.0,
            step=50.0,
            help="Transporte diario a la universidad"
        )
        
        gasto_alimentacion = st.number_input(
            "Alimentación",
            min_value=0.0,
            value=0.0,
            step=100.0,
            help="Comida durante la jornada académica"
        )
        
        gasto_entretenimiento = st.number_input(
            "Entretenimiento/Salidas",
            min_value=0.0,
            value=0.0,
            step=50.0,
            help="Salidas con amigos, cine, etc."
        )
    
    # Sección de metas de ahorro
    st.markdown("---")
    st.subheader("🎯 Metas de Ahorro")
    
    col3, col4 = st.columns(2)
    
    with col3:
        meta_ahorro = st.number_input(
            "Meta de ahorro específica ($)",
            min_value=0.0,
            value=1000.0,
            step=100.0,
            help="¿Para qué quieres ahorrar? (laptop, viaje, etc.)"
        )
        
        plazo_meses = st.slider(
            "Plazo para alcanzar la meta (meses)",
            min_value=1,
            max_value=24,
            value=6,
            help="¿En cuántos meses quieres alcanzar tu meta?"
        )
    
    with col4:
        ahorro_actual = st.number_input(
            "Ahorro actual ($)",
            min_value=0.0,
            value=0.0,
            step=100.0
        )
        
        # Selector de estrategia de ahorro
        estrategia = st.selectbox(
            "Estrategia de ahorro preferida",
            ["Moderada", "Agresiva", "Conservadora"]
        )
    
    # Botón para calcular
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        calcular = st.form_submit_button(
            "🧮 Calcular Finanzas",
            type="primary",
            use_container_width=True
        )
    
    with col_btn2:
        limpiar = st.form_submit_button(
            "🔄 Nuevo Cálculo",
            type="secondary",
            use_container_width=True
        )

# PROCESAMIENTO DE DATOS
if calcular:
    # Validación básica
    if (ingreso_trabajo == 0 and ingreso_familia == 0 and 
        ingreso_beca == 0 and otros_ingresos == 0):
        st.error("⚠️ Debes ingresar al menos una fuente de ingresos")
    else:
        # CÁLCULOS
        # Sumar ingresos totales
        ingresos_totales = (ingreso_trabajo + ingreso_familia + 
                           ingreso_beca + otros_ingresos)
        
        # Sumar gastos totales
        gastos_totales = (gasto_matricula + gasto_materiales + 
                         gasto_transporte + gasto_alimentacion + 
                         gasto_entretenimiento)
        
        # Calcular saldo mensual
        saldo_mensual = ingresos_totales - gastos_totales
        
        # Calcular ahorro necesario por mes para la meta
        if plazo_meses > 0:
            ahorro_necesario_mes = (meta_ahorro - ahorro_actual) / plazo_meses
        else:
            ahorro_necesario_mes = 0
        
        # Calcular meses para alcanzar meta con saldo actual
        if saldo_mensual > 0:
            if saldo_mensual >= ahorro_necesario_mes:
                meses_alcanzar_meta = plazo_meses
                alcanzable = "Sí"
            else:
                deficit_mensual = ahorro_necesario_mes - saldo_mensual
                meses_extra = meta_ahorro / saldo_mensual
                meses_alcanzar_meta = round(meses_extra, 1)
                alcanzable = "No (ajusta gastos o plazo)"
        else:
            meses_alcanzar_meta = "∞"
            alcanzable = "No"
        
        # Crear DataFrame para ingresos
        df_ingresos = pd.DataFrame({
            'Categoría': ['Trabajo', 'Familia', 'Becas', 'Otros'],
            'Monto': [ingreso_trabajo, ingreso_familia, 
                     ingreso_beca, otros_ingresos],
            'Tipo': ['Ingreso'] * 4
        })
        
        # Crear DataFrame para gastos
        df_gastos = pd.DataFrame({
            'Categoría': ['Matrícula', 'Materiales', 'Transporte', 
                         'Alimentación', 'Entretenimiento'],
            'Monto': [gasto_matricula, gasto_materiales, 
                     gasto_transporte, gasto_alimentacion, 
                     gasto_entretenimiento],
            'Tipo': ['Gasto'] * 5
        })
        
        # Combinar DataFrames
        df_completo = pd.concat([df_ingresos, df_gastos], ignore_index=True)
        
        # Crear DataFrame para resultados
        df_resultados = pd.DataFrame({
            'Concepto': ['Ingresos Totales', 'Gastos Totales', 'Saldo Mensual',
                        'Meta de Ahorro', 'Ahorro Actual', 'Ahorro Necesario/Mes',
                        'Plazo (meses)', '¿Meta Alcanzable?'],
            'Valor': [f"${ingresos_totales:.2f}", f"${gastos_totales:.2f}", 
                     f"${saldo_mensual:.2f}", f"${meta_ahorro:.2f}", 
                     f"${ahorro_actual:.2f}", f"${ahorro_necesario_mes:.2f}",
                     str(plazo_meses), alcanzable]
        })
        
        # Guardar en historial
        registro = {
            'fecha': datetime.now().strftime("%d/%m/%Y %H:%M"),
            'ingresos': ingresos_totales,
            'gastos': gastos_totales,
            'saldo_final': saldo_mensual,
            'meta': meta_ahorro
        }
        st.session_state.historial.append(registro)
        
        # MOSTRAR RESULTADOS
        st.markdown("---")
        st.header("📊 Resultados del Análisis Financiero")
        
        # Métricas principales
        col_met1, col_met2, col_met3, col_met4 = st.columns(4)
        
        with col_met1:
            st.metric("Ingresos Totales", f"${ingresos_totales:.2f}")
        
        with col_met2:
            st.metric("Gastos Totales", f"${gastos_totales:.2f}")
        
        with col_met3:
            delta_saldo = saldo_mensual
            st.metric("Saldo Mensual", f"${saldo_mensual:.2f}", 
                     delta=f"{delta_saldo:.2f}")
        
        with col_met4:
            if saldo_mensual > 0:
                st.metric("Estado", "✅ Positivo", delta="Saludable")
            else:
                st.metric("Estado", "⚠️ Negativo", delta="Revisar", delta_color="inverse")
        
        # Tabla de resultados usando st.dataframe
        st.subheader("📋 Resumen Financiero")
        st.dataframe(
            df_resultados,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Concepto": st.column_config.TextColumn(width="medium"),
                "Valor": st.column_config.TextColumn(width="small")
            }
        )
        
        # Gráficos
        col_graf1, col_graf2 = st.columns(2)
        
        with col_graf1:
            st.subheader("📈 Distribución de Ingresos")
            if ingresos_totales > 0:
                fig_ingresos = px.pie(
                    df_ingresos[df_ingresos['Monto'] > 0],
                    values='Monto',
                    names='Categoría',
                    color_discrete_sequence=px.colors.sequential.Blues
                )
                st.plotly_chart(fig_ingresos, use_container_width=True)
            else:
                st.info("No hay ingresos registrados")
        
        with col_graf2:
            st.subheader("📉 Distribución de Gastos")
            if gastos_totales > 0:
                fig_gastos = px.pie(
                    df_gastos[df_gastos['Monto'] > 0],
                    values='Monto',
                    names='Categoría',
                    color_discrete_sequence=px.colors.sequential.Reds
                )
                st.plotly_chart(fig_gastos, use_container_width=True)
            else:
                st.info("No hay gastos registrados")
        
        # MENSAJE INTERPRETATIVO (OBLIGATORIO)
        st.markdown("---")
        st.subheader("💡 Análisis y Recomendaciones")
        
        if saldo_mensual > 0:
            if saldo_mensual >= ahorro_necesario_mes:
                st.success(f"""
                **✅ ¡Excelente situación financiera!**
                
                - Tu saldo mensual es **positivo (${saldo_mensual:.2f})**
                - Puedes ahorrar **${ahorro_necesario_mes:.2f} mensuales** para alcanzar tu meta de ${meta_ahorro:.2f} en {plazo_meses} meses
                - **Recomendación:** Mantén esta disciplina y considera invertir parte de tus ahorros
                """)
            else:
                st.warning(f"""
                **⚠️ Situación mejorable**
                
                - Tu saldo mensual es **positivo (${saldo_mensual:.2f})** pero no suficiente para tu meta
                - Necesitas ahorrar **${ahorro_necesario_mes:.2f}** pero solo dispones de **${saldo_mensual:.2f}**
                - **Recomendación:** Revisa gastos de entretenimiento o aumenta ingresos en ${(ahorro_necesario_mes - saldo_mensual):.2f} mensuales
                """)
        else:
            st.error(f"""
            **❌ ¡Alerta financiera!**
            
            - Tus gastos **exceden tus ingresos por ${abs(saldo_mensual):.2f}**
            - **No podrás ahorrar** para tu meta en las condiciones actuales
            - **Recomendaciones urgentes:**
              1. Reduce gastos no esenciales (entretenimiento, alimentación fuera)
              2. Busca ingresos adicionales (trabajo parcial, becas)
              3. Reconsidera tu meta de ahorro o extiende el plazo
            """)
        
        # Plan de acción específico
        st.subheader("🎯 Plan de Acción Personalizado")
        
        if saldo_mensual < 0:
            st.write("**Prioridad 1: Eliminar el déficit**")
            st.write(f"Necesitas reducir gastos o aumentar ingresos en **${abs(saldo_mensual):.2f}** mensuales")
        
        st.write(f"**Para alcanzar tu meta de ${meta_ahorro:.2f}:**")
        
        if alcanzable == "Sí":
            st.write(f"✅ Ahorra **${ahorro_necesario_mes:.2f}** mensuales durante **{plazo_meses} meses**")
        else:
            st.write(f"🔴 Ajusta tu plan:")
            st.write(f"   - Aumenta el plazo a **{meses_alcanzar_meta} meses**")
            st.write(f"   - O aumenta tus ahorros mensuales en **${(ahorro_necesario_mes - saldo_mensual):.2f}**")
        
        # Exportar datos
        with st.expander("💾 Exportar análisis"):
            csv = df_resultados.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Descargar reporte en CSV",
                data=csv,
                file_name=f"analisis_financiero_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

# Limpiar datos
if limpiar:
    st.rerun()

# Pie de página
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>🧮 Calculadora Financiera Universitaria v1.0</p>
        <p>© 2024 - Herramienta para el éxito académico y financiero</p>
        <p><small>Los cálculos son estimados. Consulta con un asesor financiero para decisiones importantes.</small></p>
    </div>
    """,
    unsafe_allow_html=True
)