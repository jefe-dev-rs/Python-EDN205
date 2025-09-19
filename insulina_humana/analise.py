# VARIAVEL QUE ARMAZENA INSULINA HUMANA#
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktr" \
                "reaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"

print("Sequência pré-pró-insulina")
print(preproInsulin)
print("Comprimento da sequência: ", len(preproInsulin), "caracteres\n")

lsInsulina = "malwmrllpllallalwgpdpaaa"
bInsulina = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulina = "giveqcctsicslyqlenycn"
cInsulina = "rreaedlqvgqvelgggpgagslqplalegslqkr"
insulina = bInsulina + aInsulina

print("Sequência ls: ", lsInsulina, "tamanho", len(lsInsulina))
print("Sequência bI: ", bInsulina, "tamanho", len(bInsulina))
print("Sequência aI: ", aInsulina, "tamanho", len(aInsulina))
print("Sequência cI: ", cInsulina, "tamanho", len(cInsulina), "\n")
print("Sequência da insulina (A + B): ")
print(insulina)

pKR = {
    'c': 8.18,
    'k': 10.53,
    'h': 6.00,
    'r': 12.48,
    'd': 3.65,
    'e': 4.25,
    'y': 10.07
}
print("\nDicionário pKR: ")
print(pKR)
print("\nContagem de y: ")
print("\nQuantidade de y: ", float(insulina.count("y")))
seqContar = {x: float(insulina.count(x)) for x in ['y','c','k','h','r','d','e']}
print("\n")
print(seqContar)
print("\n")

pH = 0
while (pH <= 14):
    cargaLiquida = (
        +(sum({x: ((seqContar[x]*(10**pKR[x]))/((10**pH)+(10**pKR[x])))
        for x in ['k','h','r']}.values()))
        -(sum({x: ((seqContar[x]*(10**pH))/((10**pH)+(10**pKR[x])))
        for x in ['y','c','d','e']}.values()))
    )
    print("pH:", '{0:2f}'.format(pH), " Carga líquida: ", cargaLiquida)
    pH += 1

