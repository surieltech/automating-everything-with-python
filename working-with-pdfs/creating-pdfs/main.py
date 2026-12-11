from fpdf import FPDF

#define pdf pattern
pdf = FPDF(orientation='P', unit='pt', format='A4')
#create a new page
pdf.add_page()

pdf.image('crocodile.jpg', w=80, h=50)

pdf.set_font(family='Times', style='B', size=24)
pdf.cell(w=0, h=50, text='Crocodile', align='C', ln=1)

pdf.set_font(family='Times', style='B', size=16)
pdf.cell(w=0, h=25, text='Description', border=1, ln=1)

pdf.set_font(family='Times', size=12)
pdf.multi_cell(w=0, h=15, text='Crocodiles are large semiaquatic reptiles that live throughout the tropics in Africa, Asia, the Americas and Australia. Crocodiles are ambush predators, waiting for fish or land animals to come close, then rushing out to attack. They have long, V-shaped snouts, and their teeth are visible even when their mouths are closed.', ln=1)

pdf.set_font(family='Times', style='B', size=16)
pdf.cell(w=100, h=25, text='Kingdom:')

pdf.set_font(family='Times', size=16)
pdf.cell(w=100, h=25, text='Animalia', ln=1)


pdf.set_font(family='Times', style='B', size=16)
pdf.cell(w=100, h=25, text='Family:')

pdf.set_font(family='Times', size=16)
pdf.cell(w=100, h=25, text='Crocodylidae', ln=1)

# saves pdf
pdf.output('output.pdf')