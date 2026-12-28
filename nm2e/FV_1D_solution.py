"""
Numerical Mathematics for PDEs WS 26/27
Homework 07 Exercise 7.3
Implementation of 1D FVM
"""

import matplotlib.pyplot as plt
import numpy as np
import os

# Define the test problem:
# only u_t + a u_x = 0
def get_testproblem(initial_data):
    testproblem = {}

    # t_0: initial time
    testproblem["t0"] = 0.0

    # choice
    testproblem["initial_data"] = initial_data

    # xL,xR : domain [xL,xR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 1.0

    if (initial_data == "smooth"):
        # u0: initial data
        testproblem["u0"] = lambda x: np.sin(2*np.pi*x)

        # uexact: exact solution
        testproblem["uexact"] = lambda x, t: testproblem["u0"](x-t)

    elif (initial_data == "discontinuous"):
        # u0: initial data
        testproblem["u0"] = lambda x: np.where(abs(x - 0.5) < 0.25, 1.0, 0.0)

        # uexact: exact solution
        testproblem["uexact"] = lambda x, t: testproblem["u0"]((x - t)%1.)

    else:
        raise Exception('Stop in testproblem. Choice of test problem does not exist')
    
    # tend: final time
    testproblem["tend"] = 1.0

    return testproblem


# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # nrefine: how many refinements do we do?
    parameters["Nrefine"] = 5

    # N: number of cells (on coarsest grid)
    parameters["N"] = 40

    # max_steps: maximal number of time steps
    parameters["max_steps"] = 10000

    # CFL: CFL number used
    parameters["CFL"] = 0.8

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 0

    return parameters


def graph_solution(U, x, time, uexact, xL, xR, initial_data, numflux, initialize, final_time):

    # remove the ghost cells at the boundaries
    x_plot = x[1:-1]

    # evaluate true solution
    U_true = uexact(x_plot, time)

    if initialize:
        plt.figure(1)
        plt.ion()

    plt.figure(1)
    plt.plot(x_plot, U[1:-1], 'r.', markersize=4, label='computed solution')
    plt.plot(x_plot, U_true, 'k-', label='true solution')

    plt.title(numflux)
    plt.xlabel('x')
    plt.ylabel('u(t,x)')
    plt.xlim(xL, xR)
    plt.legend()

    if final_time == 1:
        plt.figure(2)
        plt.plot(x_plot, U[1:-1], 'r.', markersize=4, label='computed solution')
        plt.plot(x_plot, U_true, 'k-', label='true solution')

        plt.title(numflux)
        plt.xlabel('x')
        plt.ylabel('u(1,x)')
        plt.xlim(xL, xR)
        plt.legend()
        save_str = 'results/' + initial_data + '_' + numflux + '.jpg'
        plt.savefig(save_str)

    plt.show()
    plt.pause(0.1) 
    plt.clf()

def upwind(U,N):
    # TODO
    return U[0:N + 1]  # the velocity is always positive

def LW(U,N,dt,h):
    # TODO
    return 0.5*(U[0:N+1]+U[1:N+2])-0.5*(dt/h)*(U[1:N+2]-U[0:N+1])

def LF(U,N,dt,h,f):
    # TODO
    return 0.5*(f(U[0:N+1])+f(U[1:N+2]))-0.5*(h/dt)*(U[1:N+2]-U[0:N+1])

# Driver
#
# Output:
# - errL1: error in L1 norm
# - errLmax: error in maximum norm
def my_driver(numflux, testproblem, parameters, N):

    # Extract problem information
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    t0 = testproblem["t0"]
    tend = testproblem["tend"]
    u0 = testproblem["u0"]
    uexact = testproblem["uexact"]
    initial_data = testproblem["initial_data"]

    max_steps = parameters["max_steps"]
    CFL = parameters["CFL"]
    plot_freq = parameters["plot_freq"]

    def f(u): return u  # flux function for linear advection

    # Grid generation

    # calculate h: cell length in space
    h = (xR - xL) / N

    # create mesh with ghost cells
    x = np.linspace(xL - h, xR, N + 2)
    x = x + 0.5 * h

    # Initialization

    # initialize U
    U = u0(x)

    # start time marching
    time = t0
    done = 0

    # do output
    print('\n# START PROGRAM with N=%i' % N)

    # Plot initial data
    if plot_freq != 0:
        graph_solution(U, x, time, uexact, xL, xR, initial_data, numflux, True, False)

    # Time stepping
    for j in range(1, max_steps + 1):

        # set periodic boundary conditions
        # TODO 
        U[0] = U[N]
        U[N + 1] = U[1]

        # impose CFL condition to find dt
        # TODO
        smax = 1. # wave speed 
        dt = CFL * (h / smax)

        # check that time 'tend' has not been exceeded
        if (time + dt) > tend:
            dt = tend - time
            done = 1
        time = time + dt

        # do output to screen if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            print('Taking time step %i: \t update from %f \t to %f' % (j, time - dt, time))

        if(numflux == "upwind"):
            # compute the flux using upwind 
            flux = upwind(U,N)

        if(numflux == "LW"):
            # compute the flux using Lax-Wendroff 
            flux = LW(U,N,dt,h)

        if(numflux == "LF"):
            # compute the flux using Lax-Friedrichs
            flux = LF(U,N,dt,h,f)

        # advance using conservative formula
        # TODO
        U[1:-1] = U[1:-1] - (dt / h) * (flux[1: N + 1] - flux[0: N])

        # draw graph if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            graph_solution(U, x, time, uexact, xL, xR, initial_data, numflux, False, False)

        # if we have done the calculation for tend, we can stop
        if done == 1:
            print('Have reached time tend; stop now')
            break

    if j >= max_steps:
        print('Stopped after %i steps.' % max_steps)
        print('Did not suffice to reach the end time %f.' % tend)

    if plot_freq != 0:
        graph_solution(U, x, time, uexact, xL, xR, initial_data, numflux, False, True)

    # Compute error
    true_sol = uexact(x[1:-1], time)
    err = U[1:-1] - true_sol
    err_L1 = np.sum(np.abs(err) * h)
    err_max = np.max(np.abs(err))

    print('Error in L1:\t\t %3.2e' % err_L1)
    print('Error in L^infty:\t %3.2e\n' % err_max)

    return err_L1, err_max


def main():
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")

    # Choose test problem:
    #
    # Options:
    # 'smooth' : sine function
    # 'discontinuous' : function with 2 jumps
    initial_data = 'smooth'


    # Choose numerical flux:
    #
    # Options:
    # 'upwind' 
    # 'LF'
    # 'LW'
    numflux = 'upwind'

    # read in test problem:
    testproblem = get_testproblem(initial_data)

    # read in problem parameters:
    parameters = define_default_parameters()

    # call driver
    if parameters["Nrefine"] < 0:
        raise Exception("Stop in main. Nrefine negative!")

    errL1_vec = np.zeros(parameters["Nrefine"] + 1)
    errLmax_vec = np.zeros(parameters["Nrefine"] + 1)
    N_vec = np.zeros(parameters["Nrefine"] + 1)

    # call the driver routine for different grid sizes
    N = parameters["N"]
    for k in range(parameters["Nrefine"] + 1):
        [errL1, errLmax] = my_driver(numflux, testproblem, parameters, N)

        N_vec[k] = N
        errL1_vec[k] = errL1
        errLmax_vec[k] = errLmax

        N = N * 2

    # compute convergence rate
    rate = np.diff(np.log(errL1_vec)) / np.diff(np.log(1. / N_vec))
    rateLmax = np.diff(np.log(errLmax_vec)) / np.diff(np.log(1. / N_vec))

    # write results to file
    with open("results/error_" + initial_data + '_' + numflux + ".txt", "w") as f:
        f.write('\nL1 error:\n')
        f.write('%i \t %5.3e \t NaN\n' % (N_vec[0], errL1_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e \t %3.2f\n' % (N_vec[i], errL1_vec[i], rate[i - 1]))

        f.write('\nLmax error:\n')
        f.write('%i \t %5.3e \t NaN\n' % (N_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e \t %3.2f\n' % (N_vec[i], errLmax_vec[i], rateLmax[i - 1]))

    # write results to file for use in latex table
    with open("results/error_" + initial_data + '_' + numflux + "_latex.txt", "w") as f:
        f.write('N  & L1-err & L1-ord & Lmax-err & Lmax-ord\n')
        f.write('%i & %5.3e & -- & %5.3e & --\n' % (N_vec[0], errL1_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i & %5.3e & %3.2f & %5.3e & %3.2f\n' % (N_vec[i], errL1_vec[i], rate[i - 1], errLmax_vec[i], rateLmax[i - 1]))


if __name__ == '__main__':
    main()
