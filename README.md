
# Projeto de Análise Meteorológica

## Presidente Prudente - SP

Projeto acadêmico de análise de dados meteorológicos
com aplicação extensionista.

## Objetivo

Facilitar o acesso e a compreensão das informações
meteorológicas históricas pela comunidade local.

## Período analisado

01/11/2026 a 30/11/2026.

## Fonte dos dados

API histórica Open-Meteo.

https://open-meteo.com/

## Tecnologias utilizadas

- Python
- Requests
- Pandas
- DuckDB
- SQL
- Streamlit
- Google Colab

## Resultados obtidos

- Total de registros: 30
- Temperatura máxima: 35,0 °C
- Temperatura mínima: 14,8 °C
- Temperatura média: 25,32 °C
- Chuva acumulada: 151,60 mm
- Chuva média diária: 5,05 mm
- Dias com chuva: 27
- Dias sem chuva: 3

## Qualidade dos dados

As nove verificações de qualidade foram aprovadas.

Não foram identificados valores ausentes,
duplicidades, datas faltantes ou inconsistências
nos critérios avaliados.

## Estrutura dos arquivos

- app.py: dashboard interativo.
- requirements.txt: dependências do dashboard.
- meteorologia.duckdb: banco de dados.
- dados_api.json: resposta original da API.
- dados_originais.csv: dados coletados.
- dados_tratados.csv: dados tratados.
- indicadores.csv: indicadores meteorológicos.
- relatorio_qualidade.csv: checagens de qualidade.

## Instruções de execução

Com Python instalado, execute no terminal:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Limitações e cuidados éticos

Os dados são provenientes de modelos meteorológicos
e não representam necessariamente medições diretas
de uma estação meteorológica local.

O período analisado não permite estabelecer
tendências climáticas de longo prazo.

A análise é histórica e não constitui previsão
meteorológica.

O projeto não utiliza dados pessoais da comunidade.

## Devolutiva extensionista

A apresentação à comunidade e o registro das
evidências serão realizados posteriormente.

## Finalidade

Projeto acadêmico e educacional.

## Atribuição dos dados meteorológicos

Fonte: Open-Meteo Historical Weather API.
https://open-meteo.com/

Licença dos dados: Creative Commons Attribution 4.0
(CC BY 4.0).
https://creativecommons.org/licenses/by/4.0/

Dados consultados em 12/12/2026.

Localização aproximada:
Latitude: -22.1256
Longitude: -51.3889

Fuso horário: America/Sao_Paulo.

Os dados foram tratados e analisados para
finalidades acadêmicas e educacionais.
