import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from base_datos import BaseDatos
from historia import Historia
from dibujos import Dibujos

class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("El bosque misterioso")
        self.ventana.geometry("920x650")
        self.ventana.minsize(800, 580)
        self.ventana.configure(bg="#edf1e8")
        self.bd = BaseDatos()
        self.partida_id = None
        self.escena = None

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TButton", font=("Arial", 11), padding=9)
        estilo.configure("Treeview", font=("Arial", 10), rowheight=28)
        estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"))
        self.ventana.protocol("WM_DELETE_WINDOW", self.cerrar)
        self.mostrar_menu()

    def limpiar(self):
        for w in self.ventana.winfo_children():
            w.destroy()

    def titulo(self, padre, texto, size=23):
        return tk.Label(padre, text=texto, bg="#edf1e8", fg="#294b32",
                        font=("Arial", size, "bold"))

    def mostrar_menu(self):
        self.limpiar()
        marco = tk.Frame(self.ventana, bg="#edf1e8")
        marco.pack(expand=True, fill="both", padx=35, pady=30)
        self.titulo(marco, "EL BOSQUE MISTERIOSO", 28).pack(pady=(30, 8))
        tk.Label(marco, text="Una aventura donde cada decisión cambia tu camino",
                 bg="#edf1e8", fg="#526452", font=("Arial", 12)).pack(pady=5)
        tk.Label(marco, text="🌲", bg="#edf1e8", font=("Arial", 60)).pack(pady=15)
        ttk.Button(marco, text="▶  Jugar una nueva partida",
                   command=self.nueva_partida).pack(pady=9, ipadx=25)
        ttk.Button(marco, text="↻  Continuar una partida",
                   command=self.mostrar_partidas).pack(pady=9, ipadx=25)
        ttk.Button(marco, text="▤  Historial de partidas",
                   command=self.mostrar_historial).pack(pady=9, ipadx=25)
        ttk.Button(marco, text="Salir", command=self.cerrar).pack(pady=9, ipadx=25)

    def nueva_partida(self):
        nombre = simpledialog.askstring("Nueva partida", "¿Cómo se llama tu personaje?",
                                        parent=self.ventana)
        if nombre is None:
            return
        self.partida_id = self.bd.crear_partida(nombre)
        self.escena = "inicio"
        self.mostrar_escena()

    def mostrar_partidas(self):
        partidas = self.bd.listar_partidas_en_curso()
        self.limpiar()
        marco = tk.Frame(self.ventana, bg="#edf1e8")
        marco.pack(fill="both", expand=True, padx=35, pady=25)
        self.titulo(marco, "PARTIDAS EN CURSO").pack(pady=10)
        if not partidas:
            tk.Label(marco, text="No hay partidas pendientes.",
                     bg="#edf1e8", font=("Arial", 12)).pack(pady=25)
        for p in partidas:
            texto = f"Partida #{p['id']} | {p['nombre']} | Escena: {p['escena_actual']}"
            ttk.Button(marco, text=texto,
                       command=lambda partida=p: self.continuar_partida(partida["id"])
                       ).pack(fill="x", pady=5)
        ttk.Button(marco, text="Volver al menú", command=self.mostrar_menu).pack(pady=20)

    def continuar_partida(self, partida_id):
        partida = self.bd.obtener_partida(partida_id)
        if not partida or partida["estado"] != "EN CURSO":
            messagebox.showinfo("Partida", "Esta partida ya no está disponible.")
            self.mostrar_partidas()
            return
        self.partida_id = partida_id
        self.escena = partida["escena_actual"]
        self.mostrar_escena()

    def mostrar_escena(self):
        self.limpiar()
        datos = Historia.ESCENAS[self.escena]
        cont = tk.Frame(self.ventana, bg="#edf1e8")
        cont.pack(fill="both", expand=True, padx=22, pady=15)
        superior = tk.Frame(cont, bg="#edf1e8")
        superior.pack(fill="x")
        ttk.Button(superior, text="← Menú", command=self.confirmar_salir).pack(side="left")
        tk.Label(superior, text=datos["titulo"], bg="#edf1e8", fg="#294b32",
                 font=("Arial", 21, "bold")).pack(side="left", padx=20)

        cuerpo = tk.Frame(cont, bg="#edf1e8")
        cuerpo.pack(fill="both", expand=True, pady=12)
        canvas = tk.Canvas(cuerpo, width=500, height=300, highlightthickness=0)
        canvas.pack(side="left", padx=(0, 20), pady=8)
        Dibujos(canvas).dibujar(datos["personaje"], self.escena)

        panel = tk.Frame(cuerpo, bg="#edf1e8")
        panel.pack(side="left", fill="both", expand=True)
        tk.Label(panel, text=datos["texto"], wraplength=320, justify="left",
                 bg="#edf1e8", fg="#263329", font=("Arial", 12), pady=10
                 ).pack(anchor="w")
        objetos = [r["objeto"] for r in self.bd.obtener_inventario(self.partida_id)]
        inventario = ", ".join(objetos) if objetos else "Vacío"
        tk.Label(panel, text=f"Inventario: {inventario}", wraplength=320,
                 bg="#dce8d5", fg="#294b32", font=("Arial", 10, "bold"),
                 padx=10, pady=10).pack(fill="x", pady=10)

        if datos["opciones"]:
            tk.Label(panel, text="¿Qué quieres hacer?", bg="#edf1e8",
                     fg="#294b32", font=("Arial", 12, "bold")).pack(anchor="w", pady=(15, 5))
            for i, (opcion, destino) in enumerate(datos["opciones"]):
                ttk.Button(panel, text=opcion,
                           command=lambda indice=i: self.elegir(indice)
                           ).pack(fill="x", pady=6)
        else:
            ttk.Button(panel, text="Volver al menú", command=self.mostrar_menu).pack(fill="x", pady=18)
        tk.Label(cont, text="Tu progreso se guarda automáticamente.",
                 bg="#edf1e8", fg="#687668", font=("Arial", 9)).pack(anchor="w")

    def elegir(self, indice):
        self.escena = Historia.resolver_eleccion(self.escena, indice, self.bd, self.partida_id)
        if self.escena in ("tesoro", "final"):
            self.bd.finalizar_partida(self.partida_id)
        self.mostrar_escena()

    def confirmar_salir(self):
        if messagebox.askyesno("Volver al menú", "El progreso está guardado. ¿Volver al menú?"):
            self.mostrar_menu()

    def mostrar_historial(self):
        self.limpiar()
        marco = tk.Frame(self.ventana, bg="#edf1e8")
        marco.pack(fill="both", expand=True, padx=25, pady=20)
        self.titulo(marco, "HISTORIAL DE PARTIDAS").pack(pady=10)
        columnas = ("id", "nombre", "escena", "estado", "inicio", "fin")
        tabla = ttk.Treeview(marco, columns=columnas, show="headings", height=14)
        titulos = ("N.º", "Jugador", "Última escena", "Estado", "Fecha de inicio", "Fecha de fin")
        anchos = (45, 130, 125, 105, 170, 170)
        for col, titulo, ancho in zip(columnas, titulos, anchos):
            tabla.heading(col, text=titulo)
            tabla.column(col, width=ancho, anchor="center")
        for p in self.bd.listar_historial():
            tabla.insert("", "end", values=(p["id"], p["nombre"], p["escena_actual"],
                p["estado"], p["fecha_inicio"], p["fecha_fin"] or "—"))
        tabla.pack(fill="both", expand=True, pady=10)
        ttk.Button(marco, text="Ver decisiones de una partida",
                   command=lambda: self.ver_decisiones(tabla)).pack(pady=5)
        ttk.Button(marco, text="Volver al menú", command=self.mostrar_menu).pack(pady=5)

    def ver_decisiones(self, tabla):
        seleccion = tabla.selection()
        if not seleccion:
            messagebox.showwarning("Historial", "Seleccioná una partida de la tabla.")
            return
        partida_id = int(tabla.item(seleccion[0], "values")[0])
        decisiones = self.bd.obtener_decisiones(partida_id)
        ventana = tk.Toplevel(self.ventana)
        ventana.title(f"Decisiones de la partida #{partida_id}")
        ventana.geometry("480x380")
        texto = tk.Text(ventana, wrap="word", font=("Arial", 11), padx=12, pady=12)
        texto.pack(fill="both", expand=True)
        if decisiones:
            for n, d in enumerate(decisiones, 1):
                texto.insert("end", f"{n}. {d['escena']}\n   → {d['decision']}\n\n")
        else:
            texto.insert("end", "Esta partida todavía no tiene decisiones.")
        texto.configure(state="disabled")

    def cerrar(self):
        self.bd.cerrar()
        self.ventana.destroy()
