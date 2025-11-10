from flask import Flask, jsonify
import sqlite3
import json
import os

app = Flask(__name__)
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# Ruta de la base de datos
DB_PATH = os.path.abspath("cosnet_profiles.db")

# Ruta del archivo JSON exportado
JSON_PATH = os.path.abspath("perfiles.json")

# ==========================================================
# 🧩 FUNCIÓN: Obtener todos los perfiles
# ==========================================================
def obtener_profiles():
    if not os.path.exists(DB_PATH):
        print("⚠️ No se encontró la base de datos:", DB_PATH)
        return []

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            user_id INTEGER PRIMARY KEY,
            nombre TEXT,
            rol TEXT,
            rol_id INTEGER,
            especialidades TEXT,
            redes TEXT,
            proyectos TEXT,
            descripcion TEXT,
            cosplays TEXT
        )
    """)

    cursor.execute("""
        SELECT user_id, nombre, rol, rol_id, especialidades, redes, proyectos, descripcion, cosplays
        FROM profiles
    """)
    data = cursor.fetchall()
    conn.close()

    perfiles = []
    for user_id, nombre, rol, rol_id, especialidades, redes, proyectos, descripcion, cosplays in data:
        try:
            especialidades_data = json.loads(especialidades) if especialidades else []
        except json.JSONDecodeError:
            especialidades_data = [especialidades] if especialidades else []

        perfiles.append({
            "user_id": user_id,
            "nombre": nombre or "",
            "rol": rol or "",
            "rol_id": rol_id,
            "especialidades": especialidades_data,
            "redes": redes or "",
            "proyectos": proyectos or "",
            "descripcion": descripcion or "",
            "cosplays": cosplays or ""
        })

    # Guardar automáticamente el JSON
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(perfiles, f, ensure_ascii=False, indent=2)

    print(f"💾 JSON exportado correctamente: {JSON_PATH}")
    return perfiles


# ==========================================================
# 🌐 RUTAS
# ==========================================================
@app.get("/")
def home():
    print("📂 Usando base de datos:", DB_PATH)
    return "✅ API funcionando y lista."

@app.get("/profiles")
def perfiles():
    print("📁 Leyendo base de datos desde:", DB_PATH)
    perfiles = obtener_profiles()
    print(f"👥 Se encontraron {len(perfiles)} perfiles.")
    return jsonify(perfiles)


# ==========================================================
# 🚀 EJECUCIÓN
# ==========================================================
if __name__ == "__main__":
    print("🔄 Iniciando servidor Flask...")
    print("📦 Base de datos:", DB_PATH)
    app.run(host="0.0.0.0", port=5000, debug=True)
