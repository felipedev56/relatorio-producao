# 📊 Relatório de Produção — Corte e Vinco

Automação do boletim diário de produção, eliminando o preenchimento manual de planilhas.

## 💡 Problema resolvido

No setor de Corte e Vinco de uma gráfica industrial, o registro diário de produção era feito manualmente. Este projeto automatiza esse processo: lê os dados de produção em CSV e gera um relatório Excel formatado automaticamente com totais por máquina, por turno e tempo de parada por motivo.

## 🚀 Como rodar

**1. Clone o repositório**
```bash
git clone https://github.com/felipedev56/relatorio-producao.git
cd relatorio-producao
```

**2. Instale as dependências**
```bash
pip install -r requirements.txt
```

**3. Execute o script**
```bash
python main.py
```

O relatório será gerado automaticamente em `output/relatorio.xlsx`.

## 📁 Estrutura do projeto

```
relatorio-producao/
│
├── data/
│   └── producao.csv        # Dados de entrada
│
├── output/
│   └── relatorio.xlsx      # Relatório gerado
│
├── src/
│   ├── leitor.py           # Leitura e carregamento dos dados
│   ├── processador.py      # Cálculos e processamento
│   └── gerador.py          # Geração do arquivo Excel
│
├── main.py                 # Ponto de entrada
├── requirements.txt        # Dependências
└── README.md
```

## 📋 O que o relatório contém

- **Aba "Por Máquina"** — total de unidades produzidas por cada uma das 20 máquinas
- **Aba "Por Turno"** — total produzido nos turnos Manhã, Tarde e Noite
- **Aba "Paradas"** — total de minutos parados por motivo (troca de ferramental, manutenção, ajuste)

## 🛠️ Tecnologias

- Python 3
- pandas
- openpyxl

## 👨‍💻 Autor

Felipe dev — [GitHub](https://github.com/felipedev56) • [LinkedIn](https://linkedin.com/in/felipedev56)