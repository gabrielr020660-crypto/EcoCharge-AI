import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# EcoCharge AI - Sprint 2 SERS
# Simulador inteligente de gestão energética para eletropostos
# ==============================

horarios = list(range(6, 23))

consumo_eletroposto = [
    20, 25, 30, 35, 45, 55, 60, 70, 75,
    80, 85, 90, 100, 110, 105, 95, 70
]

geracao_solar = [
    0, 5, 15, 30, 50, 70, 85, 95, 100,
    90, 75, 55, 30, 10, 0, 0, 0
]

bateria = 50
capacidade_bateria = 100

energia_rede = []
energia_solar_usada = []
energia_bateria_usada = []
acoes_ia = []

for i in range(len(horarios)):
    consumo = consumo_eletroposto[i]
    solar = geracao_solar[i]

    if solar >= consumo:
        solar_usada = consumo
        rede = 0
        bateria_usada = 0

        excedente = solar - consumo
        bateria = min(capacidade_bateria, bateria + excedente)

        acao = "Usar energia solar e armazenar excedente"

    else:
        solar_usada = solar
        restante = consumo - solar

        if bateria >= restante:
            bateria_usada = restante
            bateria -= restante
            rede = 0
            acao = "Usar solar + bateria"

        else:
            bateria_usada = bateria
            restante -= bateria
            bateria = 0

            if consumo >= 90:
                reducao = restante * 0.2
                rede = restante - reducao
                acao = "Horário de pico: reduzir potência e usar rede"
            else:
                rede = restante
                acao = "Usar solar + rede elétrica"

    energia_solar_usada.append(solar_usada)
    energia_bateria_usada.append(bateria_usada)
    energia_rede.append(rede)
    acoes_ia.append(acao)

dados = pd.DataFrame({
    "Horário": horarios,
    "Consumo do Eletroposto (kWh)": consumo_eletroposto,
    "Geração Solar (kWh)": geracao_solar,
    "Energia Solar Utilizada (kWh)": energia_solar_usada,
    "Energia da Bateria Utilizada (kWh)": energia_bateria_usada,
    "Energia da Rede Utilizada (kWh)": energia_rede,
    "Ação Inteligente": acoes_ia
})

print("\n===== ECOCHARGE AI - SIMULAÇÃO DE GESTÃO ENERGÉTICA =====\n")
print(dados)

consumo_total = sum(consumo_eletroposto)
rede_total = sum(energia_rede)
solar_total = sum(energia_solar_usada)
bateria_total = sum(energia_bateria_usada)

economia = consumo_total - rede_total
percentual_economia = (economia / consumo_total) * 100

print("\n===== RESUMO DA SIMULAÇÃO =====")
print(f"Consumo total do eletroposto: {consumo_total:.2f} kWh")
print(f"Energia solar utilizada: {solar_total:.2f} kWh")
print(f"Energia da bateria utilizada: {bateria_total:.2f} kWh")
print(f"Energia da rede elétrica utilizada: {rede_total:.2f} kWh")
print(f"Redução estimada do uso da rede elétrica: {percentual_economia:.2f}%")

dados.to_csv("dados_simulados.csv", index=False)

plt.figure(figsize=(12, 6))
plt.plot(horarios, consumo_eletroposto, marker="o", label="Consumo do Eletroposto")
plt.plot(horarios, geracao_solar, marker="o", label="Geração Solar")
plt.plot(horarios, energia_rede, marker="o", label="Energia da Rede Utilizada")

plt.title("EcoCharge AI - Gestão Inteligente de Energia")
plt.xlabel("Horário")
plt.ylabel("Energia (kWh)")
plt.legend()
plt.grid(True)

plt.savefig("grafico_resultado.png")
plt.show()