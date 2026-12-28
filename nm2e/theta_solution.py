"""
Numerical Mathematics for Engineers II WS 26/27
Homework 06 Exercise 6.3
Theta schemes - Solution 
"""

import matplotlib.pyplot as plt
import numpy as np
import scipy
import os
import matplotlib.animation as animation

# Define the test problem:
# only -u''(x) = f(x)


def get_testproblem():
    testproblem = {}

    # xL, xR, yL, yR : domain [xL,xR] x [yL,yR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 1.0
    testproblem["yL"] = 0.0
    testproblem["yR"] = 1.0

    testproblem["t0"] = 0.0
    testproblem["tend"] = 0.05
    testproblem["u0"] = lambda x, y: 0*x + 0*y
    
    # right-hand-side function and exact solution
    testproblem["f"] = lambda x, y: np.where(np.logical_and(0.05<=(x-0.5)**2+(y-0.5)**2,(x-0.5)**2+(y-0.5)**2<=0.07), 1000., 0.)

    return testproblem


# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # theta parameter for the theta scheme
    parameters["theta"] = 0.5

    # N: number of inner grid points (on coarsest grid)
    parameters["N"] = 80

    # M: number of time steps
    parameters["M"] = 800

    # max_steps: maximal number of time steps
    parameters["max_steps"] = 10000

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 1

    return parameters


def get_mesh(N, xL, xR, yL, yR): 
    # calculate h: cell length in space
    # Here we assume that there is the same cell length in both directions
    h = (xR - xL) / N

    # create mesh with boundary points
    x_1D = np.linspace(xL, xR, N+1)
    y_1D = np.linspace(yL, yR, N+1)
    X_full, Y_full = np.meshgrid(x_1D, y_1D)

    # create mesh with inner points only 
    X, Y = np.meshgrid(x_1D[1:-1], y_1D[1:-1])

    return h, X, Y, X_full, Y_full


def get_fh(N,X,Y,f):
    ### TODO 
    # Initialize right hand side for the discrete system 
    # Since the Dirichlet B.C are homogeneous, rhs = source
    fh = f(X, Y).reshape((N-1)**2)
    return fh
    

def advance_time(N, h, dt, theta, fh, uh_old):
    ### TODO 
    # Assemble the reduced matrix using the Kronecker product
    S = scipy.sparse.diags([1, -2, 1], [-1, 0, 1], shape=(N-1, N-1), format="csc")
    I = scipy.sparse.identity(N-1)
    Lh = -1 /(h**2) * (scipy.sparse.kron(S, I) + scipy.sparse.kron(I, S))
    
    matrix = scipy.sparse.identity((N-1)**2) + dt * theta * Lh
    rhs = uh_old + dt * (fh - (1-theta) * Lh.dot(uh_old))

    uh_new = scipy.sparse.linalg.spsolve(matrix, rhs)
    return uh_new 

def animate_solution(frames, times, X_full, Y_full, theta, save_gif=False):
    fig, ax = plt.subplots()
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    vmin = 0.0
    vmax = max(np.max(frame) for frame in frames)
    if vmax == 0.0:
        vmax = 1.0

    im = ax.pcolormesh(
        X_full, Y_full, frames[0], cmap="hot", shading="auto", vmin=vmin, vmax=vmax
    )
    fig.colorbar(im, ax=ax)
    title = ax.set_title(
        f"Solution heat equation at t={times[0]:.4f} for theta={theta:.2f}",
        fontweight="bold",
    )

    def init():
        im.set_array(frames[0].ravel())
        title.set_text(
            f"Solution heat equation at t={times[0]:.4f} for theta={theta:.2f}"
        )
        return im, title

    def update(frame_idx):
        im.set_array(frames[frame_idx].ravel())
        title.set_text(
            f"Solution heat equation at t={times[frame_idx]:.4f} for theta={theta:.2f}"
        )
        return im, title

    anim = animation.FuncAnimation(
        fig,
        update,
        frames=len(frames),
        init_func=init,
        blit=False,
        interval=10,
        repeat=False,
    )

    plt.show()
    return anim



def my_driver(testproblem, parameters, N, M):
    # Extract problem information
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    yL = testproblem["yL"]
    yR = testproblem["yR"]
    t0 = testproblem["t0"]
    tend = testproblem["tend"]
    u0 = testproblem["u0"]
    f = testproblem["f"]
    
    theta = parameters["theta"]
    max_steps = parameters["max_steps"]
    plot_freq = parameters["plot_freq"]

    dt = (tend-t0)/M 
    
    # We assume that the domain is square
    assert np.isclose(xR-xL, yR-yL)

    # Grid generation
    h, X, Y, X_full, Y_full = get_mesh(N, xL, xR, yL, yR)

    # Initialization

    # initialize U
    solution_full = u0(X_full, Y_full)

    # Evaluate the source term at grid points 
    fh = get_fh(N, X, Y, f)
    
    all_solutions = [solution_full.copy()]
    frames = [solution_full.copy()]
    times = [t0]

    # start time marching
    time = t0
    done = 0

    # do output
    print('\n# START PROGRAM')
    
    # Time stepping
    for j in range(1, max_steps + 1):

        # check that time 'tend' has not been exceeded
        if (time + dt) > tend:
            done = 1
        time = time + dt

        # solution update
        # update the solution at inner points
        ## TODO
        solution_old = solution_full[1:-1,1:-1].reshape((N-1)**2)
        solution_new = advance_time(N,h,dt,theta,fh,solution_old)
        solution_full[1:-1,1:-1] = solution_new.reshape(N-1,N-1)
        ## TODO end
        
        all_solutions.append(solution_full.copy())

        if (plot_freq != 0) and ((j % plot_freq) == 0 or done == 1):
            frames.append(solution_full.copy())
            times.append(time)

        # if we have done the calculation for tend, we can stop
        if done == 1:
            print('Have reached time tend; stop now')
            break

    if j >= max_steps:
        print('Stopped after %i steps.' % max_steps)
        print('Did not suffice to reach the end time %f.' % tend)

    if plot_freq != 0:
        animate_solution(frames, times, X_full, Y_full, theta)
    
    return all_solutions, h

def run_convergence_study():
    testproblem = get_testproblem()

    print("\n=== Spatial Convergence via Mesh Refinement (theta = 0.5, M = 200) ===")
    params_space = define_default_parameters()
    params_space["theta"] = 0.5
    params_space["plot_freq"] = 0
    M_fixed = 200
    N_values = [8, 16, 32, 64, 128]
    discrepancies_space = []
    
    solution_coarse, h_coarse = my_driver(testproblem, params_space, N_values[0], M_fixed)

    for k in range(len(N_values) - 1):
        solution_fine, h_fine = my_driver(testproblem, params_space, N_values[k+1], M_fixed)
        solution_fine_restricted = [solution[::2, ::2].copy() for solution in solution_fine]
        d_k = max(np.max(np.abs(A - B)) for A, B in zip(solution_coarse, solution_fine_restricted))
        discrepancies_space.append(d_k)
        solution_coarse = solution_fine

    eoc_space = [np.nan] + [
        np.log2(discrepancies_space[k - 1] / discrepancies_space[k])
        for k in range(1, len(discrepancies_space))
    ]
    for k in range(len(discrepancies_space)):
        print(
            f"  N = {N_values[k]:3d} vs {N_values[k+1]:3d} | "
            f"discrepancy = {discrepancies_space[k]:.4e} | EOC = {eoc_space[k]:.2f}"
        )

    print("\n=== Temporal Convergence via Time-Step Refinement (N = 30) ===")
    params_time = define_default_parameters()
    params_time["plot_freq"] = 0
    N_fixed = 30
    M_values = [64, 128, 256, 512, 1024, 2048, 4096]

    for theta in [0, 0.5, 1.0]:
        params_time["theta"] = theta
        discrepancies_time = []
        
        solution_coarse, h_coarse = my_driver(testproblem, params_time, N_fixed, M_values[0])
        
        for k in range(len(M_values) - 1):
            solution_fine, h_fine = my_driver(testproblem, params_time, N_fixed, M_values[k+1])
            solution_fine_restricted = solution_fine[::2]
            d_k = max(np.max(np.abs(A - B)) for A, B in zip(solution_coarse, solution_fine_restricted))
            discrepancies_time.append(d_k)
            solution_coarse = solution_fine

        eoc_time = [np.nan] + [
            np.log2(discrepancies_time[k - 1] / discrepancies_time[k])
            for k in range(1, len(discrepancies_time))
        ]
        print(f"\ntheta = {theta}:")
        for k in range(len(discrepancies_time)):
            print(
                f"  M = {M_values[k]:3d} vs {M_values[k+1]:3d} | "
                f"discrepancy = {discrepancies_time[k]:.4e} | EOC = {eoc_time[k]:.2f}"
            )


# Main file for solving the 2D heat equation
# With homogeneous Dirichlet B.C. 

if __name__ == '__main__':
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")
    
    run_convergence_study()

    # read in test problem:
    testproblem = get_testproblem()

    # read in problem parameters:
    parameters = define_default_parameters()

    # call the driver routine for the given grid sizes
    N = parameters["N"]
    M = parameters["M"]
    _, _ = my_driver(testproblem, parameters, N, M)
    


