"""
Numerical Mathematics II for Engineers WS 26/27
Homework 09 Exercise 9.3
High-order finite volume scheme with slope limiters for the linear advection equation
"""

import matplotlib.pyplot as plt
import numpy as np
import os

# Define the test problem:
# only u_t + a u_x = 0 with periodic boundary conditions
def get_testproblem(testfunction):
    testproblem = {}

    testproblem["a"] = 1.0

    # t_0: initial time
    testproblem["t0"] = 0.0

    # xL,xR : domain [xL,xR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 1.0

    # tend: final time
    testproblem["tend"] = 1.0

    # choice
    testproblem["choice"] = testfunction

    # u0: initial data
    if (testfunction == "smooth"):
        testproblem["u0"] = lambda x: np.sin(2 * np.pi * x)
    elif (testfunction == "disc"):
        testproblem["u0"] = lambda x: np.where(abs(x - 0.5) < 0.25, 1.0, 0.0)
    else:
        raise Exception(
            'Stop in testproblem. Choice of test problem does not exist')

    # uexact: exact solution
    testproblem["uexact"] = lambda x, t: testproblem["u0"](
        (x - t * testproblem["a"]) % 1.0)

    return testproblem


# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # nrefine: how many refinements do we do?
    parameters["Nrefine"] = 0

    # N: number of cells (on coarsest grid)
    parameters["N"] = 80

    # max_steps: maximal number of time steps
    parameters["max_steps"] = 10000

    # CFL: CFL number used
    parameters["CFL"] = 0.4

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 10

    return parameters


def graph(U_comp, x_plot, time, uexact, xL, xR, method, testfunction, initialize, final_time):
    # evaluate true solution
    U_true = uexact(x_plot, time)

    if initialize:
        plt.figure(1)
        plt.ion()

    plt.figure(1)
    plt.plot(x_plot, U_comp, 'r.', markersize=4, label='computed solution')
    plt.plot(x_plot, U_true, 'k-', label='true solution')
    plt.title(method)
    plt.xlabel('x')
    plt.ylabel('u')
    plt.xlim(xL, xR)

    if final_time == 1:
        plt.figure(2)
        plt.plot(x_plot, U_comp, 'r.', markersize=4,
                 label='computed solution')
        plt.plot(x_plot, U_true, 'k-', label='true solution')
        plt.title(method)
        plt.xlabel('x')
        plt.ylabel('u(1,x)')
        plt.xlim(xL, xR)
        plt.legend()
        save_str = 'results/' + method + '_' + testfunction + '.jpg'
        plt.savefig(save_str)

    plt.show()
    plt.pause(0.1)
    plt.clf()


# Upwind flux for the linear advection equation u_t + a u_x = 0
# UL, UR: values to the left and to the right of the cell interfaces
def upwind(UL, UR, a):
    if a > 0:
        return a * UL
    else:
        return a * UR



# Compute minmod of two input arguments (componentwise for arrays).
def minmod2(V1, V2):
    return 0.5 * (np.sign(V1) + np.sign(V2)) * np.minimum(np.abs(V1), np.abs(V2))


# Compute minmod of three input arguments (componentwise for arrays).
def minmod3(V1, V2, V3):
    return minmod2(minmod2(V1, V2), V3)


# Compute the slopes in the inner cells of U (i.e., all cells except the first and the last one).
# limiter: 'const', 'nolim', 'minmod' or 'MC'
def slope_limiters(limiter, U, h):

    UL = U[0: -2]
    UC = U[1: -1]
    UR = U[2:]

    if limiter == "const":
        slope = np.zeros(U.size - 2)
    elif limiter == "nolim":
        slope = (UR - UL) / (2 * h)
    elif limiter == "minmod":
        slope = minmod2((UC-UL)/h, (UR-UC)/h)
    elif limiter == "MC":
        slope = minmod3((UR-UL)/(2 * h), 2 * (UC-UL) / h, 2 * (UR-UC) / h)

    return slope


# Advance in time with the forward Euler method.
def advance_in_time_euler(U, fu_rhs, dt):
    return U + dt * fu_rhs(U)


# Advance in time with Heun's method.
def advance_in_time_heun(U, fu_rhs, dt):
    U1 = U + dt * fu_rhs(U)
    U2 = U1 + dt * fu_rhs(U1)
    return (U + U2) * 0.5


# Driver
#
# Output:
# - errL1: error in L1 norm
# - errLmax: error in maximum norm


def my_driver(limiter, scheme_order, testproblem, parameters, N):

    # Extract problem information
    a = testproblem["a"]
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    t0 = testproblem["t0"]
    tend = testproblem["tend"]
    u0 = testproblem["u0"]
    uexact = testproblem["uexact"]
    testfunction = testproblem["choice"]

    max_steps = parameters["max_steps"]
    CFL = parameters["CFL"]
    plot_freq = parameters["plot_freq"]

    # Grid generation

    # calculate h: cell length in space
    h = (xR - xL) / N

    # number of ghost cells
    n_ghost = scheme_order

    # create mesh with ghost cells
    x = np.linspace(xL - h * n_ghost, xR + h * (n_ghost - 1), N + 2*n_ghost)
    x = x + 0.5 * h
    ind_dof = range(n_ghost, N + n_ghost)

    # Initialization

    # initialize U
    U = u0(x)

    # start time marching
    time = t0
    done = 0

    # do output
    print('\n# START PROGRAM')

    # Plot initial data
    if plot_freq != 0:
        graph(U[ind_dof], x[ind_dof], time, uexact, xL, xR,
              limiter, testfunction, True, False)

    # function to set periodic boundary conditions
    def set_pbc(U):
        for i in range(0, n_ghost):
            U[i] = U[N + i]
            U[N + n_ghost + i] = U[n_ghost + i]

    # Time stepping
    for j in range(1, max_steps + 1):
        # note: initialization of boundary conditions at
        # the beginning of the time-step loop has been
        # moved to the update step so that both schemes
        # can use the same framework

        # impose CFL condition to find dt
        smax = abs(a)  # wave speed of the linear advection equation
        dt = CFL * (h / smax)

        # check that time 'tend' has not been exceeded
        if (time + dt) > tend:
            dt = tend - time
            done = 1
        time = time + dt

        # do output to screen if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            print('Taking time step %i: \t update from %f \t to %f' %
                  (j, time - dt, time))

        if scheme_order == 1:
            def fu_rhs(U):
                # step 1: update ghost values {0, N+1}
                set_pbc(U)

                # step 2: compute the values on the left and on the right of the
                # interfaces and compute the upwind fluxes
                UL = U[0:-1]
                UR = U[1:]

                flux = upwind(UL, UR, a)

                # step 3: compute right-hand side [1:N+1[
                rhs = np.zeros(N+2)
                rhs[1: -1] = - (flux[1:] - flux[0: -1]) / h

                return rhs

            U = advance_in_time_euler(U, fu_rhs, dt)

        elif scheme_order == 2:
            def fu_rhs(U):
                # step 1: update ghost values {0, 1, N+2, N+3}
                set_pbc(U)

                # step 2: compute slope for cells [1:N+3[
                slope = slope_limiters(limiter, U, h)

                # step 3: compute the values on the left and on the right of the
                # interfaces and compute the upwind fluxes
                UL = U[1:-2] + 0.5 * h * slope[0: -1]
                UR = U[2:-1] - 0.5 * h * slope[1:]

                flux = upwind(UL, UR, a)

                # step 4: compute right-hand side [2:N+2[
                rhs = np.zeros(N+4)
                rhs[2: -2] = - (flux[1:] - flux[0: -1]) / h

                return rhs

            U = advance_in_time_heun(U, fu_rhs, dt)

        else:
            raise Exception(
                'Stop in my_driver. Choice of scheme order does not exist')

        # draw graph if wished
        if (plot_freq != 0) and (j % plot_freq) == 0:
            graph(U[ind_dof], x[ind_dof], time, uexact, xL, xR,
                  limiter, testfunction, False, False)

        # if we have done the calculation for tend, we can stop
        if done == 1:
            print('Have reached time tend; stop now')
            break

    if j >= max_steps:
        print('Stopped after %i steps.' % max_steps)
        print('Did not suffice to reach the end time %f.' % tend)

    if plot_freq != 0:
        graph(U[ind_dof], x[ind_dof], time, uexact, xL, xR,
              limiter, testfunction, False, True)

    # Compute error
    true_sol = uexact(x[ind_dof], time)
    err = U[ind_dof] - true_sol
    err_L1 = np.sum(np.abs(err) * h)
    err_max = np.max(np.abs(err))

    print('Error in L1:\t\t %3.2e' % err_L1)
    print('Error in L^infty:\t %3.2e\n' % err_max)

    return err_L1, err_max

# Main file for solving the linear advection equation u_t + a u_x = 0
# with periodic boundary conditions using the upwind flux and a
# piecewise linear reconstruction with the slopes
#  -- const (slopes = 0)
#  -- nolim (central difference quotient)
#  -- minmod
#  -- MC


def main():
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")

    # Choose test problem:
    #
    # Options:
    # 'disc': discontinuous function with 2 jumps
    # 'smooth': sine function
    testfunction = 'smooth'

    # Choose limiter:
    # Options:
    # 'const'    : slope = 0
    # 'nolim'    : unlimited central difference quotients
    # 'minmod'   : minmod limiter
    # 'MC'       : MC limiter
    limiter = 'const'

    # Scheme order:
    # scheme_order = 1:  piecewise constant data, Euler time stepping
    # scheme_order = 2:  slope limiter reconstruction, 2nd order Heun
    scheme_order = 2

    # read in test problem:
    testproblem = get_testproblem(testfunction)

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
        [errL1, errLmax] = my_driver(
            limiter, scheme_order, testproblem, parameters, N)

        N_vec[k] = N
        errL1_vec[k] = errL1
        errLmax_vec[k] = errLmax

        N = N * 2

    # compute convergence rate
    rate = np.diff(np.log(errL1_vec)) / np.diff(np.log(1. / N_vec))
    rateLmax = np.diff(np.log(errLmax_vec)) / np.diff(np.log(1. / N_vec))

    # write results to file
    with open("results/error_" + testfunction + "_" + limiter + ".txt", "w") as f:
        f.write('\nL1 error:\n')
        f.write('%i \t %5.3e \t NaN\n' % (N_vec[0], errL1_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e \t %3.2f\n' %
                    (N_vec[i], errL1_vec[i], rate[i - 1]))

        f.write('\nLmax error:\n')
        f.write('%i \t %5.3e \t NaN\n' % (N_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e \t %3.2f\n' %
                    (N_vec[i], errLmax_vec[i], rateLmax[i - 1]))

    # write results to file for use in latex table
    with open("results/error_" + testfunction + "_" + limiter + "_latex.txt", "w") as f:
        f.write('N  & L1-err & L1-ord & Lmax-err & Lmax-ord\n')
        f.write('%i & %5.2e & -- & %5.2e & --\n' %
                (N_vec[0], errL1_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i & %5.2e & %3.2f & %5.2e & %3.2f\n' % (
                N_vec[i], errL1_vec[i], rate[i - 1], errLmax_vec[i], rateLmax[i - 1]))


if __name__ == '__main__':
    main()
