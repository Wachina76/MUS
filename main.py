import time
from engine import crear_baraja, repartir, comparar_manos
from ia import IA
from ui import limpiar_pantalla, dibujar_cabecera, imprimir_mano

class JuegoMus:
    def __init__(self):
        self.marcador = {"Pareja A": 0, "Pareja B": 0}
        self.jugadores = [
            {"id": 0, "nombre": "Tú", "mano": []},
            {"id": 1, "nombre": "IA 1", "ia": IA("IA 1", "amarrategui"), "mano": []},
            {"id": 2, "nombre": "Socio", "ia": IA("Socio"), "mano": []},
            {"id": 3, "nombre": "IA 2", "ia": IA("IA 2", "farolera"), "mano": []}
        ]
        self.ronda = 1

    def jugar(self):
        while max(self.marcador.values()) < 40:
            limpiar_pantalla()
            dibujar_cabecera(self.marcador, self.ronda)
            
            baraja = crear_baraja()
            manos = repartir(baraja)
            for i in range(4): self.jugadores[i]['mano'] = manos[i]
            
            imprimir_mano(self.jugadores[0]['mano'])
            
            for lance in ["grande", "chica", "pares", "juego"]:
                print(f"\n>> Fase de {lance.upper()}...")
                time.sleep(1)
                ganador_id = 0
                for i in range(1, 4):
                    if comparar_manos(self.jugadores[ganador_id]['mano'], self.jugadores[i]['mano'], lance) == 2:
                        ganador_id = i
                
                equipo = "Pareja A" if ganador_id % 2 == 0 else "Pareja B"
                self.marcador[equipo] += 1
                print(f"Gana {lance}: {self.jugadores[ganador_id]['nombre']}")
            
            self.ronda += 1
            time.sleep(3)
        print("¡FIN DE LA PARTIDA!")

if __name__ == "__main__":
    JuegoMus().jugar()