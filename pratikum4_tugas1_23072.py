import pygame
import sys

# Inisialisasi pygame
pygame.init()

# Membuat jendela (width x height)
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Contoh Garis di Pygame")

# Warna (R, G, B)
YELLOW = (255, 255, 0)
DARK_GREEN = (0, 100, 0)



# Loop utama
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Isi background hitam
    screen.fill(DARK_GREEN)

    # Gambar garis putih
    pygame.draw.line(screen, YELLOW, (350, 50), (350, 250), 3)


    # Update tampilan
    pygame.display.flip()

# Keluar
pygame.quit()
sys.exit()