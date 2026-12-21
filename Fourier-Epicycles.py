import subprocess
import pygame
import cmath
import math

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("comicsans", 25, True)

def dft(p):
    zs = [complex(a, b) for a, b in p]
    N = len(zs)
    result = []

    for k in range(-N // 2, N // 2):
        total = 0
        for n in range(N):
            t_n = 2 * math.pi * n / N
            total += zs[n] * cmath.exp(-1j * k * t_n)
        c = total / N
        result.append((k, abs(c), cmath.phase(c)))

    return result


def rgb(time):
    return 127.5 * math.sin(time) + 127.5


def to_desmos(circles, count):
    x_terms = []
    y_terms = []
    for k, r, phase in circles[:count]:
        x_terms.append(f"{r:.3f}cos({k}t + {phase:.3f})")
        y_terms.append(f"{-r:.3f}sin({k}t + {phase:.3f})")   # -r flips y for Desmos
    return "(" + " + ".join(x_terms) + ", " + " + ".join(y_terms) + ")"


def load_background(path):
    image = pygame.image.load(path).convert()

    # scale to fit window without stretching
    scale = min(WIDTH / image.get_width(), HEIGHT / image.get_height())
    size = (int(image.get_width() * scale), int(image.get_height() * scale))
    image = pygame.transform.smoothscale(image, size)
    image.set_alpha(100)
    pos = ((WIDTH - size[0]) // 2, (HEIGHT - size[1]) // 2)
    return image, pos


t = 0
tip_x = 0
tip_y = 0
bg_pos = (0, 0)
dt = 2 * math.pi / 180
trail = []
points = []
circles = []
running = True
drawing = False
background = None
clear_button = pygame.Rect(WIDTH - 100, 10, 90, 36)

# main branch
while running:
    t += dt
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.DROPFILE:
                background, bg_pos = load_background(event.file)

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if clear_button.collidepoint(event.pos):
                points = []
                circles = []
                trail = []
                background = None
            else:
                points = []
                drawing = True

        elif event.type == pygame.MOUSEMOTION:
            if drawing:
                points.append(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and drawing:
            drawing = False
            if len(points) > 1:
                circles = dft(points)
                circles = sorted(circles, key=lambda c: (c[0] != 0, -c[1]))
                t = 0
                trail = []

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d and circles:
                text = to_desmos(circles, 100)
                subprocess.run("clip", input = text, text = True)
                print("Copied equation to clipboard")

    # drawinh
    screen.fill((255, 255, 255))
    if background is not None:
        screen.blit(background, bg_pos)

    if len(points) > 1:
        pygame.draw.lines(screen, (2, 2, 2), False, points, 1)

    cx = 0
    cy = 0
    color = (rgb(30 * t + 100), rgb(20 * t + 50), rgb(20 * t + 200))
    for freq, r, phase in circles:
        theta = freq * t + phase
        tip_x = cx + r * math.cos(theta)
        tip_y = cy + r * math.sin(theta)
        if freq != 0:
            pygame.draw.circle(screen, color, (cx, cy), r, 3)
            pygame.draw.line(screen, color, (cx, cy), (tip_x, tip_y), 1)
        cx = tip_x
        cy = tip_y

    if circles and t <= 2 * math.pi + dt:
        trail.append((tip_x, tip_y))

    if len(trail) > 1:
        pygame.draw.lines(screen, "black", False, trail, 3)

    # clear button
    hovering = clear_button.collidepoint(pygame.mouse.get_pos())
    pygame.draw.rect(screen, (210, 210, 210) if hovering else (235, 235, 235), clear_button, border_radius = 16)
    pygame.draw.rect(screen, (0, 0, 0), clear_button, 1, border_radius = 16)
    label = font.render("Clear", True, (0, 0, 0))
    screen.blit(label, label.get_rect(center = clear_button.center))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()