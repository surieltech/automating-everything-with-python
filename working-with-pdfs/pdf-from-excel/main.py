import pandas
from fpdf import FPDF

df = pandas.read_excel('data.xlsx')
# (linha comentada no original) mostraria a tabela inteira no terminal
#print(df)

# percorre cada linha da tabela.
for index, row in df.iterrows():
    #cria um novo pdf para cada linha da tabela
    pdf = FPDF(orientation='P', unit='pt', format='A4')
    pdf.add_page()

    pdf.set_font(family='Times', style='B', size=24)
    pdf.cell(w=0, h=50, text=row['name'], align='C', ln=1)

    #percorre as colunas da tabela, menos a primeira
    for column in df.columns[1:]:
        pdf.set_font(family='Times', style='B', size=16)
        #escreve o nome da coluna
        pdf.cell(w=100, h=25, text=f"{column.title()}:")

        #escreve o valor da coluna
        pdf.set_font(family='Times', size=16)
        pdf.cell(w=100, h=25, text=row[column], ln=1)

    pdf.output(f"{row['name']}.pdf")