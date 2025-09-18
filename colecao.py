#LISTA
listaFrutas = ["uva", "banana", "laranja"]
print("Minha lista de frutas original: ", listaFrutas)
print(type(listaFrutas))
print(listaFrutas[0])
print(listaFrutas[1])
print(listaFrutas[2])
listaFrutas[0] = "Manga"
print("Minha lista de frutas alterada: ", listaFrutas)

#TUPLAS
tuplaFrutas = ("maca", "banana", "laranja")
print("A minha TUPLA de frutas é: ",tuplaFrutas)
print(type(tuplaFrutas))

#DICIONÁRIO
dicioFrutas = {
    "Ricardo": "Limao",
    "Carol": "Manga",
    "Taciara": "Tangerina"
}
print("Meu dicionário de frutas é: ", dicioFrutas)
print(type(dicioFrutas))
print(dicioFrutas["Carol"])
print(dicioFrutas["Ricardo"])
print(dicioFrutas["Taciara"])