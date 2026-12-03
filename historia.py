class Historia:
    ESCENAS = {
        "inicio": {
            "titulo": "El despertar",
            "texto": "Despiertas en medio de un bosque. No recuerdas cómo llegaste hasta aquí. Frente a ti se abren dos caminos.",
            "personaje": "explorador",
            "opciones": [("Adentrarte en el bosque", "bosque"), ("Buscar un refugio", "refugio")]
        },
        "bosque": {
            "titulo": "El bosque profundo",
            "texto": "Llegas a una zona más profunda. Encuentras una cueva y escuchas el sonido de un río.",
            "personaje": "explorador",
            "opciones": [("Explorar la cueva", "cueva"), ("Seguir el río", "rio")]
        },
        "cueva": {
            "titulo": "La cueva",
            "texto": "Entras en una cueva oscura. En el suelo encuentras una llave antigua que parece importante.",
            "personaje": "explorador",
            "opciones": [("Agarrar la llave y salir", "bosque"),
                         ("Ignorar la llave y salir", "bosque")]
        },
        "rio": {
            "titulo": "El río",
            "texto": "Llegas a un río. Un puente de madera cruza hacia el otro lado y parece conducir a una salida.",
            "personaje": "explorador",
            "opciones": [("Cruzar el puente", "cruzar"), ("Volver al bosque", "bosque")]
        },
        "refugio": {
            "titulo": "El refugio",
            "texto": "Encuentras una pequeña cabaña. Dentro hay una mochila con provisiones.",
            "personaje": "explorador",
            "opciones": [("Tomar las provisiones", "bosque"),
                         ("Salir de la cabaña", "bosque")]
        },
        "tesoro": {
            "titulo": "¡El tesoro!",
            "texto": "La llave abre una puerta secreta. Detrás encuentras un tesoro. ¡Has ganado la aventura!",
            "personaje": "ganador", "opciones": []
        },
        "final": {
            "titulo": "La puerta cerrada",
            "texto": "Llegas hasta una puerta cerrada. No tienes la llave para abrirla. La aventura termina aquí.",
            "personaje": "triste", "opciones": []
        }
    }

    @staticmethod
    def resolver_eleccion(escena, indice, bd, partida_id):
        datos = Historia.ESCENAS[escena]
        decision, destino = datos["opciones"][indice]
        bd.guardar_decision(partida_id, decision, datos["titulo"])

        # Los objetos se agregan al inventario, pero la escena siguiente es bosque.
        if escena == "cueva" and indice == 0:
            bd.agregar_objeto(partida_id, "Llave antigua")

        elif escena == "refugio" and indice == 0:
            bd.agregar_objeto(partida_id, "Provisiones")

        elif escena == "rio" and indice == 0:
            destino = "tesoro" if bd.tiene_objeto(partida_id, "Llave antigua") else "final"

        bd.guardar_escena(partida_id, destino)
        return destino
