import pygame

#HOLA!! he creado este script para que obtengas los tiempos de la letra de tu canción, recuerda leer las instrucciones para personalizar el app en README.md!

pygame.mixer.init()
pygame.mixer.music.load("Calidez.wav") 
pygame.mixer.music.play()

print("Presiona Enter cada vez que empiece un párrafo nuevo.")
print("Al terminar cierra la ventana o Ctrl+C\n")

tiempos = []

while pygame.mixer.music.get_busy():
    input()
    t = pygame.mixer.music.get_pos() / 1000.0
    tiempos.append(t)
    print(f"  [{len(tiempos)}] → {t:.1f}s")

print("\n--- Copia esto en tu script principal ---")
print("lyrics = [")
print('    (0, ""),  # agrega el texto de cada parrafo')
for i, t in enumerate(tiempos):
    print(f'    ({t:.1f}, "párrafo {i+1}"),')
print("]")