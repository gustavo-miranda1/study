"""
Numerical Mathematics for Engineers II WS 26/27
Homework 02 Exercise 2.2
1D heat equation
"""


import matplotlib.pyplot as plt
import numpy as np
import scipy
import os

# Define the test problem:
# u_t - u_xx = f
def get_testproblem():
    testproblem = {}

    # t_0: initial time
    testproblem["t0"] = 0.0

    # xL,xR : domain [xL,xR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 3*np.pi/2.

    # tend: final time
    testproblem["tend"] = 1.0

    # uexact: exact solution
    testproblem["uexact"] = lambda x, t: np.exp(-t)*np.sin(x)

    # u0: initial data
    testproblem["u0"] = lambda x: testproblem["uexact"](x, testproblem["t0"])

    # ga, gb: boundary conditions:
    testproblem["ga"] = lambda x: 0
    testproblem["gb"] = lambda t: - np.exp(-t) 

    return testproblem


# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # nrefine: how many refinements do we do?
    parameters["Nrefine"] = 0

    # N: number of grid points (on coarsest grid)
    parameters["N"] = 80

    # N_time: numer of time steps
    parameters["N_time"] = 20

    # max_steps: maximal number of time steps
    parameters["max_steps"] = 10000

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 1

    return parameters


def graph(U_comp, x_plot, time, uexact, xL, xR, initialize, final_time):
    # evaluate true solution
    U_true = uexact(x_plot, time)

    if initialize:
        plt.figure(1)
        plt.ion()

    plt.figure(1)
    plt.plot(x_plot, U_comp, 'r.', markersize=4, label='computed solution')
    plt.plot(x_plot, U_true, 'k-', label='true solution')
    plt.xlabel('x')
    plt.ylabel('u')
    plt.xlim(xL, xR)
    plt.ylim(-1, +1)

    if final_time == 1:
        plt.figure(2)
        plt.plot(x_plot, U_comp, 'r.', markersize=4,
                 label='computed solution')
        plt.plot(x_plot, U_true, 'k-', label='true solution')
        plt.xlabel('x')
        plt.ylabel('u')
        plt.xlim(xL, xR)
        plt.ylim(-1, +1)
        plt.legend()
        save_str = 'results/heat.png'
        plt.savefig(save_str)

    plt.show()
    plt.pause(0.1)
    plt.clf()

def create_matrices(N, dt, dx):    ### TODO 
    matrix_left = scipy.sparse.csr_matrix(
        scipy.sparse.diags([
            np.full(N-2, -0.5 * dt / dx / dx),
            np.full(N-1, 1 + dt / dx / dx),
            np.full(N-2, -0.5 * dt / dx / dx)], [-1, 0, 1]))

    matrix_right = scipy.sparse.csr_matrix(
        scipy.sparse.diags([
            np.full(N-2, 0.5 * dt / dx / dx),
            np.full(N-1, 1 - dt / dx / dx),
            np.full(N-2, 0.5 * dt / dx / dx)], [-1, 0, 1]))
    return matrix_left, matrix_right


def get_rhs(matrix_right, U, dt, g): ## TODO 
    return matrix_right @ U[1:-1] + 0.5 * dt * g  


def update_boundaries(U, g, time, dt, dx, ga, gb): ##TODO
    g[0] = (ga(time-dt) + ga(time)) / dx / dx       
    g[-1] = (gb(time-dt) + gb(time)) / dx / dx
    U[0] = ga(time)
    U[-1] = gb(time)


# Driver
#
# Output:
# - errLmax: error in maximum norm
def my_driver(testproblem, parameters):

    # Extract problem information
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    t0 = testproblem["t0"]
    tend = testproblem["tend"]
    u0 = testproblem["u0"]
    uexact = testproblem["uexact"]
    ga = testproblem["ga"]
    gb = testproblem["gb"]

    dt = (testproblem["tend"] - testproblem["t0"]) / parameters["N_time"]
    N = parameters["N"]
    max_steps = parameters["max_steps"]
    plot_freq = parameters["plot_freq"]

    # Grid generation

    # calculate dx: cell length in space
    dx = (xR - xL) / N 

    # create mesh with boundary points
    x = np.linspace(xL, xR, N + 1)

    # Initialization

    # initialize U
    U = u0(x)

    # setup matrices
    matrix_left, matrix_right = create_matrices(N, dt, dx)

    # setup vector of boundary condition 
    g = np.zeros(N-1)

    # start time marching
    time = t0
    done = 0

    # do output
    print('\n# START PROGRAM')

    # Plot initial data
    if plot_freq != 0:
        graph(U, x, time, uexact, xL, xR, True, False)

    # Time stepping
    for j in range(1, max_steps + 1):

        # check that time 'tend' has not been exceeded
        if (time + dt) > tend:
            done = 1
        time = time + dt

        # do output to screen if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            print('Taking time step %i: \t update from %f \t to %f' %
                  (j, time - dt, time))

        # solution update
        # update the vector of boundary conditions and the boundary values of U
        update_boundaries(U, g, time, dt, ga, gb)
        rhs = get_rhs(matrix_right, U, dt, dx, g)

        # update the solution at inner points 
        U[1:-1] = scipy.sparse.linalg.spsolve(matrix_left, rhs) ## TODO

        # draw graph if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            graph(U, x, time, uexact, xL, xR, False, False)

        # if we have done the calculation for tend, we can stop
        if done == 1:
            print('Have reached time tend; stop now')
            break

    if j >= max_steps:
        print('Stopped after %i steps.' % max_steps)
        print('Did not suffice to reach the end time %f.' % tend)

    if plot_freq != 0:
        graph(U, x, time, uexact, xL, xR, False, True)

    # compute error
    true_sol = uexact(x, time)
    err = U - true_sol
    err_max = np.max(np.abs(err))

    print('Error:\t %3.2e\n' % err_max)

    return err_max


def main():
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")

    # read in test problem:
    testproblem = get_testproblem()

    # read in problem parameters:
    parameters = define_default_parameters()

    # call driver
    if parameters["Nrefine"] < 0:
        raise Exception("Stop in main. Nrefine negative!")

    err_vec = np.zeros(parameters["Nrefine"] + 1)
    N_vec = np.zeros(parameters["Nrefine"] + 1)

    # call the driver routine for different grid sizes
    for k in range(parameters["Nrefine"] + 1):
        err_max = my_driver(testproblem, parameters)

        N_vec[k] = parameters["N_time"]
        err_vec[k] = err_max

        parameters["N_time"] = parameters["N_time"] * 2
        parameters["N"] = parameters["N"] * 2

    # compute convergence rate
    rate = np.diff(np.log(err_vec)) / np.diff(np.log(1. / N_vec))
            
    # print convergence rate
    print('\n N \t| \t err \t | p \n')
    print('%i \t %5.3e \t NaN\n' % (N_vec[0], err_vec[0]))
    for i in range(1, parameters["Nrefine"] + 1):
        print('%i \t %5.3e \t %3.2f\n' %
            (N_vec[i], err_vec[i], rate[i - 1]))

    # write results to file for use in latex table
    with open("results/error_latex.txt", "w") as f:
        f.write('\\begin{tabular}{ccc}\n')
        f.write('\\hline N  & err & p \\\\ \n\\hline \n')
        f.write('%i & %5.3e & -- \\\\ \n' %
                (N_vec[0], err_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i & %5.3e & %3.2f \\\\ \n' % (
                N_vec[i], err_vec[i], rate[i - 1]))
        f.write("\\hline\n")
        f.write('\\end{tabular}\n')


if __name__ == '__main__':
    main()
