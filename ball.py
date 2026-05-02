from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random
import math

# ---------------- PHYSICS ----------------
y_pos = 4.0
x_pos = 0.0
z_pos = 0.0

vel_y = 0.0
vel_x = 0.05
vel_z = 0.04

gravity = -0.015
bounce_factor = -0.75

friction = 0.97
stop_threshold = 0.003

# ---------------- INIT ----------------
def init():
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.02, 0.02, 0.05, 1.0)

    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    light_pos = [6.0, 10.0, 8.0, 1.0]
    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)

    glEnable(GL_COLOR_MATERIAL)
    glShadeModel(GL_SMOOTH)

# ---------------- DISPLAY ----------------
def display():
    global y_pos, x_pos, z_pos

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(8, 7, 14,  0, 2, 0,  0, 1, 0)

    # ground
    glPushMatrix()
    glDisable(GL_LIGHTING)
    glColor3f(0.1, 0.7, 0.2)
    glTranslatef(0, -1, 0)
    glScalef(12, 0.2, 12)
    glutSolidCube(1)
    glEnable(GL_LIGHTING)
    glPopMatrix()

    # shadow
    glPushMatrix()
    glDisable(GL_LIGHTING)
    glColor4f(0, 0, 0, 0.3)
    glTranslatef(x_pos, -0.95, z_pos)
    glScalef(1.4, 0.01, 1.4)
    glutSolidSphere(1, 30, 30)
    glEnable(GL_LIGHTING)
    glPopMatrix()

    # ball
    glPushMatrix()
    glTranslatef(x_pos, y_pos, z_pos)
    glColor3f(0.2, 0.4, 1.0)
    glutSolidSphere(1.0, 70, 70)
    glPopMatrix()

    glutSwapBuffers()

# ---------------- UPDATE ----------------
def update(value):
    global y_pos, x_pos, z_pos
    global vel_y, vel_x, vel_z

    # gravity
    vel_y += gravity
    y_pos += vel_y

    # movement
    x_pos += vel_x
    z_pos += vel_z

    # ground collision
    if y_pos < 0:
        y_pos = 0
        vel_y *= bounce_factor

        # stop tiny bouncing noise
        if abs(vel_y) < stop_threshold:
            vel_y = 0

        # slight randomness only if still moving fast
        if abs(vel_x) > 0.01:
            vel_x += random.uniform(-0.005, 0.005)
        if abs(vel_z) > 0.01:
            vel_z += random.uniform(-0.005, 0.005)

    # friction
    vel_x *= friction
    vel_z *= friction

    # boundary bounce
    if abs(x_pos) > 6:
        vel_x *= -1
    if abs(z_pos) > 6:
        vel_z *= -1

    # ---------------- FINAL STOP LOGIC ----------------
    if abs(vel_x) < stop_threshold:
        vel_x = 0

    if abs(vel_z) < stop_threshold:
        vel_z = 0

    if abs(vel_y) < stop_threshold and y_pos == 0:
        vel_y = 0

    # HARD FREEZE (important fix)
    if vel_x == 0 and vel_y == 0 and vel_z == 0:
        return  # full stop

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# ---------------- RESHAPE ----------------
def reshape(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, w / h, 1, 100)
    glMatrixMode(GL_MODELVIEW)

# ---------------- MAIN ----------------
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(900, 700)
    glutCreateWindow(b"Bouncing Ball")

    init()

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutTimerFunc(0, update, 0)

    glutMainLoop()

if __name__ == "__main__":
    main()