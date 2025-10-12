import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import random
import math

vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

edges = (
    (0,1), (1,2), (2,3), (3,0),
    (4,5), (5,7), (7,6), (6,4),
    (0,4), (1,5), (2,7), (3,6)
)

def Cube():
    glColor3f(1, 1, 1)
    glBegin(GL_LINES)
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

def draw_ball(pos, radius=0.2, slices=16, stacks=16):
    glPushMatrix()
    glTranslatef(*pos)
    glColor3f(1, 0, 0)
    quad = gluNewQuadric()
    gluSphere(quad, radius, slices, stacks)
    gluDeleteQuadric(quad)
    glPopMatrix()

def main():
    pygame.init()
    display = (800,600)
    pygame.display.set_mode(display, DOUBLEBUF|OPENGL)
    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
    glTranslatef(0.0,0.0, -5)

    # Ball state
    ball_pos = [0.0, 0.0, 0.0]
    ball_vel = [random.uniform(-0.03, 0.03) for _ in range(3)]
    ball_radius = 0.2
    cube_limit = 1 - ball_radius

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # Move ball
        for i in range(3):
            ball_pos[i] += ball_vel[i]
            if ball_pos[i] > cube_limit:
                ball_pos[i] = cube_limit
                ball_vel[i] *= -1
            elif ball_pos[i] < -cube_limit:
                ball_pos[i] = -cube_limit
                ball_vel[i] *= -1

        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        glPushMatrix()
        glRotatef(pygame.time.get_ticks() * 0.03, 3, 1, 1)  # Slowly spin the cube
        Cube()
        draw_ball(ball_pos, ball_radius)
        glPopMatrix()
        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    main()