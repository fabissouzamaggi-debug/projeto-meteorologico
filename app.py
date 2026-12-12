
import streamlit as st
import pandas as pd
import duckdb
from pathlib import Path

# Configuração da página
st.set_page_config(
    page_title="Painel Meteorológico",
    page_icon="🌦️",
    layout="wide"
)

# Localização do banco de dados
pasta = Path(__file__).resolve().parent

# Carregamento dos dados
with duckdb.connect(
    str(pasta / "meteorologia.duckdb"),
    read_only=True
) as con:
    df = con.execute("""
        SELECT * FROM meteorologia
        ORDER BY data
    """).df()

df["data"] = pd.to_datetime(df["data"])

# Cabeçalho
st.title("🌦️ Painel Meteorológico")
st.subheader("Presidente Prudente - SP")

st.write(
    "Análise histórica de novembro de 2026"
)

# Filtro interativo
periodo = st.sidebar.date_input(
    "Selecione o período",
    value=(
        df["data"].min().date(),
        df["data"].max().date()
    ),
    min_value=df["data"].min().date(),
    max_value=df["data"].max().date()
)

if len(periodo) != 2:
    st.info("Selecione as duas datas.")
    st.stop()

inicio, fim = periodo

filtrado = df[
    (df["data"].dt.date >= inicio) &
    (df["data"].dt.date <= fim)
]

if filtrado.empty:
    st.warning("Nenhum registro encontrado.")
    st.stop()

# Indicadores meteorológicos
st.header("Indicadores meteorológicos")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Temperatura máxima",
    f'{filtrado["temperatura_maxima"].max():.1f} °C'
)

c2.metric(
    "Temperatura mínima",
    f'{filtrado["temperatura_minima"].min():.1f} °C'
)

c3.metric(
    "Temperatura média",
    f'{filtrado["temperatura_media"].mean():.2f} °C'
)

c4, c5, c6 = st.columns(3)

c4.metric(
    "Chuva acumulada",
    f'{filtrado["precipitacao_mm"].sum():.2f} mm'
)

c5.metric(
    "Dias com chuva",
    int((filtrado["precipitacao_mm"] > 0).sum())
)

c6.metric(
    "Dias sem chuva",
    int((filtrado["precipitacao_mm"] == 0).sum())
)

# Gráfico de temperaturas
st.header("Variação das temperaturas")

st.line_chart(
    filtrado.set_index("data")[
        [
            "temperatura_maxima",
            "temperatura_media",
            "temperatura_minima"
        ]
    ]
)

st.caption("Temperaturas em graus Celsius (°C).")

# Gráfico de precipitação
st.header("Precipitação diária")

st.bar_chart(
    filtrado.set_index("data")["precipitacao_mm"]
)

st.caption("Precipitação em milímetros (mm).")

# Tabela de dados
st.header("Dados meteorológicos")

st.dataframe(
    filtrado,
    hide_index=True
)

# Download dos dados
st.download_button(
    "Baixar dados selecionados em CSV",
    filtrado.to_csv(index=False).encode("utf-8-sig"),
    file_name="dados_meteorologicos.csv",
    mime="text/csv"
)

# Fonte e limitações
st.divider()

st.markdown("""
### Fonte e limitações

- Fonte: API histórica Open-Meteo.
- Município: Presidente Prudente - SP.
- Dia com chuva: precipitação superior a zero.
- Dados provenientes de modelos meteorológicos.
- Não representam necessariamente medições
  diretas de uma estação local.
- A análise é histórica, não uma previsão.
- O período não permite estabelecer tendências
  climáticas de longo prazo.

**Projeto acadêmico de análise de dados.**

Tecnologias: Python, Pandas, DuckDB e Streamlit.
""")
