import sqlite3
from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

# --- BASE DE DATOS PROFESIONAL ---
def init_db():
    conn = sqlite3.connect('taller.db')
    cursor = conn.cursor()
    # Clientes de San Pedro
    cursor.execute('''CREATE TABLE IF NOT EXISTS clientes 
        (id INTEGER PRIMARY KEY AUTOINCREMENT, tel TEXT UNIQUE, nombre TEXT, puntos INTEGER DEFAULT 0)''')
    # Historial de reparaciones (Para saber qué le hiciste a cada 110cc o 150cc)
    cursor.execute('''CREATE TABLE IF NOT EXISTS historial 
        (id INTEGER PRIMARY KEY AUTOINCREMENT, tel TEXT, detalle TEXT, fecha TEXT)''')
    conn.commit()
    conn.close()

init_db()

# --- LÓGICA DE NEGOCIO POTENTE ---

@app.route('/bot', methods=['POST'])
def taller_bot():
    msg = request.values.get('Body', '').lower().strip()
    num = request.values.get('From') # Teléfono del cliente
    
    # 1. MENÚ PRINCIPAL (Marca Personal)
    if any(word in msg for word in ['hola', 'inicio', 'buen', 'menu']):
        return responder(
            "🛠️ *FRANCO MECÁNICA - GESTIÓN DIGITAL* 🏍️\n"
            "Bienvenido al taller #1 en *B° Eva Perón Mza 8 Lote 5*.\n\n"
            "Escribí una opción para continuar:\n"
            "1️⃣ *SERVICE* (Precios 110cc / 150cc)\n"
            "2️⃣ *TURNO* (Reservar fecha)\n"
            "3️⃣ *HISTORIAL* (¿Qué le hicimos a mi moto?)\n"
            "4️⃣ *PROMOS* (2x1 y Service Gratis)\n"
            "5️⃣ *UBICACION* (GPS / Mapa)\n\n"
            "✅ *Trabajo Garantizado - San Pedro de Jujuy*"
        )

    # 2. CALCULADORA DE PRECIOS AUTOMÁTICA
    if '1' in msg or 'service' in msg:
        return responder(
            "💰 *PRECIOS MANO DE OBRA (Marzo 2026)*\n"
            "🛠️ *Motos 110cc:* $15.000\n"
            "🛠️ *Motos 150cc:* $25.000\n"
            "✨ *Lavado de regalo* con el Service Total.\n\n"
            "⚠️ *Nota:* Los repuestos se presupuestan aparte según la falla."
        )

    # 3. SISTEMA DE TURNOS CON AVISO
    if '2' in msg or 'turno' in msg:
        # Aquí el bot "toma nota" y vos después revisás la DB o los mensajes
        return responder(
            "📅 *AGENDAR TURNO*\n"
            "Por favor, respondé este mensaje con:\n"
            "• Tu Nombre\n"
            "• Modelo de la moto\n"
            "• Falla o Service\n\n"
            "🚀 *Franco recibirá tu pedido y te confirmará la hora en minutos.*"
        )

    # 4. FUNCIÓN PRO: HISTORIAL DEL CLIENTE
    if '3' in msg or 'historial' in msg:
        # Esto fideliza al cliente porque sentís que cuidás su moto
        return responder(
            "📋 *TU FICHA TÉCNICA*\n"
            "Estamos digitalizando tus reparaciones pasadas.\n"
            "Si ya hiciste un service antes, escribí *'BUSCAR'* para ver qué le cambiamos."
        )

    # 5. PROMOS Y FIDELIZACIÓN (Tu sistema de 5 referidos)
    if '4' in msg or 'promo' in msg:
        return responder(
            "🔥 *PROMOS ACTIVAS*\n"
            "👥 *PROMO AMIGOS:* Traen 2 motos juntas y cada service sale *$20.000* (mano de obra).\n"
            "🌟 *PLAN REFERIDOS:* Recomendanos a 5 amigos. Cuando ellos terminen su service, ¡el tuyo es *TOTALMENTE GRATIS*!"
        )

    # 6. UBICACIÓN CON MAPA
    if '5' in msg or 'ubicacion' in msg:
        return responder(
            "📍 *FRANCO MECÁNICA*\n"
            "B° Eva Perón Mza 8 Lote 5\n"
            "San Pedro de Jujuy.\n"
            "⏰ Lunes a Sábados: 09:00 - 19:00hs.\n\n"
            "🔗 *Link de Google Maps:* [Aquí iría tu link]"
        )

    # RESPUESTA INTELIGENTE SI NO ENTIENDE
    return responder("🤔 No entendí eso, Franco. Escribí *INICIO* para ver todas las opciones del taller.")

def responder(texto):
    return f"<?xml version='1.0' encoding='UTF-8'?><Response><Message>{texto}</Message></Response>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
