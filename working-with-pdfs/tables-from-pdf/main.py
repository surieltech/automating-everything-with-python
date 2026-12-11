import tabula

table = tabula.read_pdf('weather.pdf', pages=1)
#mostraria no terminal todas as tabelas encontradas
# print(table)

#mostra o tipo do primeiro item da lista.
print(type(table[0]))

#converte a PRIMEIRA tabela encontrada (table[0]) em um arquivo CSV
table[0].to_csv('output.csv', index=None)