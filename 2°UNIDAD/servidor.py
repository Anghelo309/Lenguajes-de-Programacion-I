
import socket
import threading
import json

HOST = "0.0.0.0"
PUERTO = 5000
NUM_JUGADORES = 2

# Estado inicial de las Torres de Hanói
torres = {
    "A": [4, 3, 2, 1],
    "B": [],
    "C": []
}

turno = 1
clientes = {}
bloqueo = threading.Lock()


def enviar(conexion, datos):
    mensaje = json.dumps(datos) + "\n"
    conexion.sendall(mensaje.encode("utf-8"))


def estado_actual():
    return {
        "tipo": "estado",
        "torres": torres,
        "turno": turno,
        "ganador": len(torres["C"]) == 4
    }


def transmitir(datos):
    for conexion in list(clientes.values()):
        try:
            enviar(conexion, datos)
        except OSError:
            pass


def manejar_jugador(conexion, jugador):
    global turno

    archivo = conexion.makefile("r", encoding="utf-8")

    try:
        for linea in archivo:
            if not linea.strip():
                continue

            datos = json.loads(linea)

            if datos.get("accion") != "mover":
                continue

            origen = datos.get("origen")
            destino = datos.get("destino")

            with bloqueo:
                if jugador != turno:
                    enviar(conexion, {
                        "tipo": "error",
                        "mensaje": "No es tu turno."
                    })
                    continue

                if origen not in torres or destino not in torres:
                    continue

                if origen == destino or not torres[origen]:
                    continue

                disco = torres[origen][-1]

                if torres[destino] and torres[destino][-1] < disco:
                    enviar(conexion, {
                        "tipo": "error",
                        "mensaje": "Movimiento no permitido."
                    })
                    continue

                torres[origen].pop()
                torres[destino].append(disco)

                if len(torres["C"]) != 4:
                    turno = 2 if turno == 1 else 1

                transmitir(estado_actual())

    except (ConnectionError, OSError, json.JSONDecodeError):
        print(f"Jugador {jugador} desconectado.")

    finally:
        archivo.close()
        conexion.close()


def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    servidor.bind((HOST, PUERTO))
    servidor.listen(NUM_JUGADORES)

    print("=" * 40)
    print(" SERVIDOR DE TORRES DE HANOI")
    print("=" * 40)
    print(f"Esperando jugadores en el puerto {PUERTO}...")

    try:
        for jugador in range(1, NUM_JUGADORES + 1):
            conexion, direccion = servidor.accept()

            clientes[jugador] = conexion

            print(f"Jugador {jugador} conectado desde {direccion}")

            enviar(conexion, {
                "tipo": "bienvenida",
                "jugador": jugador
            })

        with bloqueo:
            transmitir(estado_actual())

        print("¡Los dos jugadores están conectados!")
        print("La partida ha comenzado.")

        for jugador, conexion in clientes.items():
            hilo = threading.Thread(
                target=manejar_jugador,
                args=(conexion, jugador),
                daemon=True
            )
            hilo.start()

        # Mantener activo el servidor
        threading.Event().wait()

    except KeyboardInterrupt:
        print("\nCerrando servidor...")

    finally:
        for conexion in clientes.values():
            conexion.close()

        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()
