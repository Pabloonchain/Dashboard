# dashboard_crypto.py
import requests
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

st.set_page_config(page_title="Crypto Dashboard", layout="wide")
st.title(" Dashboard de Mercado Cripto by Pablo Gomez")
st.markdown("Datos en tiempo real desde **CoinGecko API**")

# Selección de criptos
cryptos = ["bitcoin", "ethereum", "cardano", "solana"]
crypto = st.selectbox("Selecciona una criptomoneda:", cryptos)

# Llamada API
url = f"https://api.coingecko.com/api/v3/coins/{crypto}/market_chart"
params = {"vs_currency": "usd", "days": 30}
response = requests.get(url, params=params)
data = response.json()

# Preprocesar datos
prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
prices["date"] = pd.to_datetime(prices["timestamp"], unit="ms")
volumes = pd.DataFrame(data["total_volumes"], columns=["timestamp", "volume"])
volumes["date"] = pd.to_datetime(volumes["timestamp"], unit="ms")

# Mostrar métricas
col1, col2 = st.columns(2)
col1.metric("Precio Actual (USD)", f"${prices['price'].iloc[-1]:,.2f}")
col2.metric("Volumen 24h", f"${volumes['volume'].iloc[-1]:,.0f}")


# Gráfico de precio
st.subheader(f" Evolución del precio de {crypto.capitalize()} (últimos 30 días)")
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(prices["date"], prices["price"], label="Precio USD")

# Cambiar tamaño de las etiquetas
ax.set_xlabel("Fecha", fontsize=10)
ax.set_ylabel("Precio (USD)", fontsize=10)
ax.tick_params(axis='x', labelsize=8)
ax.tick_params(axis='y', labelsize=8)

ax.legend(fontsize=10)
st.pyplot(fig)



# Gráfico de volumen
st.subheader(" Volumen de transacciones (USD)")
fig2, ax2 = plt.subplots(figsize=(10, 4))
ax2.bar(volumes["date"], volumes["volume"], width=0.8, color="orange")

ax2.yaxis.set_major_formatter(mtick.StrMethodFormatter('{x:,.0f}'))

# Cambiar tamaño de etiquetas
ax2.set_xlabel("Fecha", fontsize=10)
ax2.set_ylabel("Volumen", fontsize=10)
ax2.tick_params(axis='x', labelsize=8)
ax2.tick_params(axis='y', labelsize=8)
st.pyplot(fig2)




st.markdown("Fuente: [CoinGecko API](https://www.coingecko.com/)")