from src.leitor import carregar_dados
from src.gerador import gerar_relatorio
from src.processador import calcular_por_maquina, calcular_por_turno, calcular_paradas_minutos

df = carregar_dados()

maquina = calcular_por_maquina(df)
turno = calcular_por_turno(df)
paradas = calcular_paradas_minutos(df)

gerar_relatorio(maquina, turno, paradas)