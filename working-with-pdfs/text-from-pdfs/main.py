import pymupdf as fitz

with fitz.open("students.pdf") as pdf:
    for page in pdf:
        #elemento visual para separar as paginas
        print(50*'-')
        #imprime todo o texto do pdf
        print(page.get_text())

        #imprime so a primeira pagina do pdf
        # page1=pdf[0].get_text()
        # print(page1)