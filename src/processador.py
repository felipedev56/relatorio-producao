def calcular_por_maquina(df):
    df["total_unidades"] = df["pilhas"] * df["unidades_por_pilha"]
    resultado = df.groupby("maquina")["total_unidades"].sum()
    return resultado

def calcular_por_turno(df):
    resultado = df.groupby("turno")["total_unidades"].sum()
    return resultado

def calcular_paradas_minutos(df):
    resultado = df.groupby("motivo_parada")["minutos_parada"].sum()
    return resultado