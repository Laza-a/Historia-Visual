import sqlite3

class BaseDatos:
    def __init__(self, archivo="aventura.db"):
        self.conexion = sqlite3.connect(archivo)
        self.conexion.row_factory = sqlite3.Row
        self.crear_tablas()

    def crear_tablas(self):
        c = self.conexion.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS partidas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            escena_actual TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'EN CURSO',
            fecha_inicio TEXT DEFAULT CURRENT_TIMESTAMP,
            fecha_fin TEXT
        )""")
        c.execute("""
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partida_id INTEGER NOT NULL,
            objeto TEXT NOT NULL,
            FOREIGN KEY(partida_id) REFERENCES partidas(id)
        )""")
        c.execute("""
        CREATE TABLE IF NOT EXISTS decisiones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partida_id INTEGER NOT NULL,
            decision TEXT NOT NULL,
            escena TEXT NOT NULL,
            FOREIGN KEY(partida_id) REFERENCES partidas(id)
        )""")
        self.conexion.commit()

    def crear_partida(self, nombre):
        c = self.conexion.cursor()
        c.execute("INSERT INTO partidas(nombre, escena_actual, estado) VALUES (?, 'inicio', 'EN CURSO')",
                  (nombre.strip() or "Jugador",))
        self.conexion.commit()
        return c.lastrowid

    def listar_partidas_en_curso(self):
        return self.conexion.execute(
            "SELECT * FROM partidas WHERE estado='EN CURSO' ORDER BY id DESC"
        ).fetchall()

    def listar_historial(self):
        return self.conexion.execute("SELECT * FROM partidas ORDER BY id DESC").fetchall()

    def obtener_partida(self, partida_id):
        return self.conexion.execute("SELECT * FROM partidas WHERE id=?", (partida_id,)).fetchone()

    def guardar_escena(self, partida_id, escena):
        self.conexion.execute("UPDATE partidas SET escena_actual=? WHERE id=?", (escena, partida_id))
        self.conexion.commit()

    def guardar_decision(self, partida_id, decision, escena):
        self.conexion.execute(
            "INSERT INTO decisiones(partida_id, decision, escena) VALUES (?, ?, ?)",
            (partida_id, decision, escena))
        self.conexion.commit()

    def agregar_objeto(self, partida_id, objeto):
        existe = self.conexion.execute(
            "SELECT id FROM inventario WHERE partida_id=? AND objeto=?",
            (partida_id, objeto)).fetchone()
        if not existe:
            self.conexion.execute(
                "INSERT INTO inventario(partida_id, objeto) VALUES (?, ?)",
                (partida_id, objeto))
            self.conexion.commit()

    def tiene_objeto(self, partida_id, objeto):
        return self.conexion.execute(
            "SELECT id FROM inventario WHERE partida_id=? AND objeto=?",
            (partida_id, objeto)).fetchone() is not None

    def obtener_inventario(self, partida_id):
        return self.conexion.execute(
            "SELECT objeto FROM inventario WHERE partida_id=? ORDER BY id",
            (partida_id,)).fetchall()

    def obtener_decisiones(self, partida_id):
        return self.conexion.execute(
            "SELECT escena, decision FROM decisiones WHERE partida_id=? ORDER BY id",
            (partida_id,)).fetchall()

    def finalizar_partida(self, partida_id):
        self.conexion.execute("""
        UPDATE partidas SET escena_actual='terminado', estado='FINALIZADA',
        fecha_fin=CURRENT_TIMESTAMP WHERE id=?
        """, (partida_id,))
        self.conexion.commit()

    def cerrar(self):
        self.conexion.close()
