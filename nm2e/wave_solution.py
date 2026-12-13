"""
Numerical Mathematics for Engineers II WS 26/27
Homework 03 Exercise 3.4
Analytical solution of the wave equation
"""

# import needed libraries and packages:
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def init():
    # Since the plot already starts with the correct initial data, we can just return it.
    return line,

def update(frame):
    current_t = t[frame]
    
    # Compute the exact solution for the current time point
    u = np.sin(x + current_t) + np.sin(x - current_t)
    
    line.set_ydata(u)
    
    # Update the legend label dynamically
    line.set_label(f'u(t, x), t = {current_t:.2f}')
    ax.legend(loc='upper right')
    
    return line,
	

if __name__ == "__main__":
    
    # Problem parameters
    T = 10. # final time
    N = 250 # number of cells for the space grid
    M = 500 # number of time steps for the time grid
    
    # Define space and time grids
    x = np.linspace(0, 2 * np.pi, N + 1)  
    t = np.linspace(0, T, M + 1)
    
    # Set up figure and axis
    fig, ax = plt.subplots()
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-2.5, 2.5)
    ax.set_xlabel('x')
    ax.set_ylabel('u(t, x)')
    
    # Compute the initial profile u_init
    u_init = 2*np.sin(x)
    
    # Initialize the plot with the initial condition while returning the Line2D object line
    line, = ax.plot(x, u_init, 'b-', label=f'u(t, x), t = {t[0]:.2f}')
    ax.legend(loc='upper right')
    
    # Create the animation using matplotlib.animation.FuncAnimation
    anim = animation.FuncAnimation(fig, update, frames=len(t), init_func=init, blit=False, interval=20)
    
    plt.show()