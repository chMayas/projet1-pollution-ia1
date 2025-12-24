import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Projet 1 – IA1 : Pollution de l’air")
st.write("Analyse descriptive des données de pollution")

df = pd.read_csv("pollution.csv")

st.header("Aperçu des données")
st.dataframe(df.head())

st.header("Statistiques descriptives")
st.write(df.describe())

st.header("Répartition de la qualité de l’air")
fig1, ax1 = plt.subplots()
sns.countplot(x="Qualite_air", data=df, ax=ax1)
st.pyplot(fig1)

st.header("Matrice de corrélation")
fig2, ax2 = plt.subplots(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), cmap="coolwarm", ax=ax2)
st.pyplot(fig2)

st.header("Distribution PM2.5 et PM10")
fig3, ax3 = plt.subplots()
sns.boxplot(data=df[["PM2.5", "PM10"]], ax=ax3)
st.pyplot(fig3)

st.header("Interprétation")
st.write("""
- Les polluants CO, NO2 et SO2 sont fortement liés à la qualité de l’air.
- Les zones proches des industries présentent une pollution plus élevée.
- Les particules fines PM2.5 et PM10 contiennent plusieurs valeurs extrêmes.
""")
st.write("Fin du rapport.")