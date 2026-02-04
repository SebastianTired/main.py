#ejercicio
meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
    "ROFL": "una respuesta a una broma","SHEESH": "ligera desaprobación",
    "CREEPY": "aterrador, siniestro", "AGGRO": "ponerse agresivo/enojado"
            }

word = input("Escribe una palabra que no entiendas, CRINGE, LOL, ROFL, SHEESH, CREEPY, AGGRO (¡ALGUNA DE ESTAS PALABRAS!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
    # ¿Qué debemos hacer si se encuentra la palabra?
