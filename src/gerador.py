import openpyxl
import os

def gerar_relatorio(maquina, turno, motivo_parada):
    wb = openpyxl.Workbook()

    aba_maquina = wb.active
    aba_maquina.title = "Por Máquina"

    aba_turno = wb.create_sheet("Por turno")

    aba_paradas = wb.create_sheet("Paradas")

    aba_maquina.append(["Máquina", "Total Unidades"])
    for index, valor in maquina.items():
        aba_maquina.append([index, valor])

    aba_turno.append(["Turno", "Total de Turnos"])
    for index, valor in turno.items():
        aba_turno.append([index, valor])

    aba_paradas.append(["Motivo", "Total Minutos"])
    for index, valor in motivo_parada.items():
        aba_paradas.append([index, valor])

    caminho = os.path.join(os.path.dirname(__file__), "..", "output", "relatorio.xlsx")
    wb.save(caminho)