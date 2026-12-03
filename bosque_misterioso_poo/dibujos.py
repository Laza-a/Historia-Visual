import tkinter as tk

class Dibujos:
    def __init__(self, canvas):
        self.canvas = canvas

    def dibujar(self, tipo, escena):
        c = self.canvas
        c.delete("all")
        fondos = {"cueva": "#55545b", "rio": "#c8dfc9", "refugio": "#d9e5d1",
                  "tesoro": "#f2e5ae", "final": "#b8c1b5"}
        c.configure(bg=fondos.get(escena, "#dce9d4"))

        if escena == "cueva":
            c.create_polygon(0, 230, 70, 65, 145, 145, 220, 35, 310, 150,
                             400, 55, 500, 230, fill="#292b32", outline="")
        elif escena == "rio":
            c.create_rectangle(0, 175, 500, 300, fill="#6ba9c7", outline="")
            c.create_polygon(175, 175, 205, 175, 340, 300, 310, 300,
                             fill="#8b684b", outline="#60472f")
            for y in (195, 225, 255):
                c.create_line(185, y, 325, y+45, fill="#d5b18a", width=4)
        elif escena == "refugio":
            c.create_rectangle(115, 125, 385, 285, fill="#9b704b", outline="#65452f", width=3)
            c.create_polygon(90, 135, 250, 35, 410, 135, fill="#68452f", outline="#4b3427", width=3)
            c.create_rectangle(215, 195, 285, 285, fill="#49352b")
        elif escena == "tesoro":
            c.create_oval(70, 30, 430, 390, fill="#f8df86", outline="")
            c.create_rectangle(170, 175, 330, 275, fill="#9b5d28", outline="#58351c", width=4)
            c.create_rectangle(160, 145, 340, 200, fill="#c58a3f", outline="#58351c", width=4)
        elif escena == "final":
            c.create_rectangle(170, 60, 330, 300, fill="#634c3c", outline="#35291f", width=5)
            c.create_rectangle(190, 85, 310, 300, fill="#44372f")
        else:
            for x in (35, 95, 390, 455):
                c.create_rectangle(x-7, 180, x+7, 300, fill="#765238", outline="")
                c.create_oval(x-42, 110, x+42, 215, fill="#4e8054", outline="#3d6742", width=2)
            c.create_rectangle(0, 260, 500, 300, fill="#78966b", outline="")

        # Personaje explorador dibujado con formas geométricas
        c.create_oval(190, 260, 315, 290, fill="#788b78", outline="")
        c.create_line(225, 225, 215, 270, fill="#35404b", width=12)
        c.create_line(275, 225, 285, 270, fill="#35404b", width=12)
        c.create_line(205, 272, 228, 272, fill="#3b3029", width=9)
        c.create_line(278, 272, 300, 272, fill="#3b3029", width=9)
        c.create_oval(188, 130, 230, 210, fill="#8b5b39", outline="#543a2a", width=2)
        c.create_polygon(215, 145, 285, 145, 300, 230, 205, 230,
                         fill="#527b52", outline="#365338", width=3)
        c.create_rectangle(270, 155, 300, 210, fill="#9b633b", outline="#5a3b27", width=2)
        c.create_oval(218, 75, 282, 145, fill="#e8b98c", outline="#815b43", width=2)
        c.create_oval(216, 70, 284, 112, fill="#49352a", outline="")
        c.create_rectangle(207, 100, 293, 110, fill="#b58a4e", outline="#684b2d")
        c.create_rectangle(224, 62, 276, 101, fill="#b58a4e", outline="#684b2d")
        c.create_oval(235, 112, 242, 119, fill="#292522", outline="")
        c.create_oval(258, 112, 265, 119, fill="#292522", outline="")
        if tipo == "ganador":
            c.create_arc(238, 116, 263, 137, start=200, extent=140, style="arc", outline="#7a352a", width=2)
            c.create_text(250, 28, text="¡LO LOGRASTE!", fill="#7b5b17", font=("Arial", 15, "bold"))
        elif tipo == "triste":
            c.create_arc(238, 127, 263, 145, start=20, extent=140, style="arc", outline="#7a352a", width=2)
            c.create_text(250, 28, text="FIN DEL CAMINO", fill="#4a4a4a", font=("Arial", 14, "bold"))
        else:
            c.create_arc(238, 116, 263, 137, start=200, extent=140, style="arc", outline="#7a352a", width=2)
