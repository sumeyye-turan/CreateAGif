import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
line_plotted, = ax.plot([], [])
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1.1, 1.1)

x = np.linspace(0, 2 * np.pi, 100)

def AnimationFunction(frame):
    y = np.cos(x + 2 * np.pi * frame / 100)
    line_plotted.set_data(x, y)
    return line_plotted,

anim_created = FuncAnimation(fig, AnimationFunction, frames=100, interval=50)

anim_created.save("cos_wave.gif", writer=PillowWriter(fps=20))

plt.close()