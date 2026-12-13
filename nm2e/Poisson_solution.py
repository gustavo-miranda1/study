"""
Numerical Mathematics for Engineers II WS 25/26
Homework 01 Exercise 1.1
1D Poisson equation - Solution 
"""

import matplotlib.pyplot as plt
import numpy as np
import scipy
import time
import os
import sys


def get_testproblem(choice):
    testproblem = {}

    # xL,xR : domain [xL,xR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 1.0

    # Choose test problem
    # Options:
    # 'const': constant right-hand-side function
    # 'sin': sine right-hand-side function
    testproblem["choice"] = choice
    
    # right-hand-side function and exact solution
    if (choice == "const"):
        testproblem["f"] = lambda x: x * 0 + 1
        testproblem["uexact"] = lambda x: -(x - 0.5) ** 2 / 2.0 + 0.125   ## TODO
    elif (choice == "sin"):
        testproblem["f"] = lambda x: np.sin(np.pi * x)
        testproblem["uexact"] = lambda x: np.sin(np.pi * x)/np.pi**2  ## TODO
    else:
        raise Exception(
            'Stop in testproblem. Choice of test problem does not exist')

    return testproblem


# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # Choose solver
    # Options:
    # 'full': reduced system represented with a dense matrix
    # 'sparse': reduced system represented with a sparse matrix
    parameters["solver"] = 'full'

    # N: number of inner grid points (on coarsest grid)
    parameters["N"] = 20

    # nrefine: how many refinements do we do?
    parameters["Nrefine"] = 6

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 0

    return parameters


# plot computed and exact solution
def graph(U_comp, x_plot, uexact, xL, xR):
    # evaluate true solution
    U_true = uexact(x_plot)

    plt.figure(1)
    plt.ion()

    plt.figure(1)
    plt.plot(x_plot, U_comp, 'r.', markersize=4, label='computed solution')
    plt.plot(x_plot, U_true, 'k-', label='true solution')
    plt.xlabel('x')
    plt.ylabel('u')
    plt.xlim(xL, xR)
    plt.legend()
    save_str = 'results/solution.eps'
    plt.savefig(save_str)

    plt.show()
    plt.pause(2.0)
    plt.clf()


def get_rhs_diag(f,N,x,dx):
    # create right-hand-side vector
    rhs = f(x[1:-1])    ## TODO 

    # compute diagonals of matrix and store each of them in a vector,
    # which we will use later on to set up the matrix
    l = np.full(N-2, -1 / (dx*dx))  ## TODO
    d = np.full(N-1,  2 / (dx*dx))  ## TODO
    r = np.full(N-2, -1 / (dx*dx))  ## TODO

    return rhs, l, d, r


def my_driver(testproblem, parameters, N):
    # Extract problem information
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    f = testproblem["f"]
    uexact = testproblem["uexact"]
    plot_freq = parameters["plot_freq"]
    solver_type = parameters["solver"]

    # Grid generation
    # calculate dx: cell length in space
    dx = (xR - xL) / N

    # create mesh with boundary nodes
    x = np.linspace(xL, xR, N + 1)

    solution_left = uexact(xL)
    solution_right = uexact(xR)

    rhs, l, d, r = get_rhs_diag(f,N,x,dx) 

    # solve with full matrix
    if solver_type == "full":
        t = time.time()   ## TODO 

        # create full matrix
        matrix = np.zeros((N-1, N-1))
        for entries, offset in zip([l, d, r], [-1, 0, 1]):
            matrix += np.diag(entries, offset)

        # note: the result of the last three lines can also be accomplished
        # matrix = functools.reduce(
        #     lambda a, b: a + np.diag(b[0], b[1]), zip([l, d, r], [-1, 0, 1]), np.zeros((N, N)))

        # solve
        solution = np.linalg.solve(matrix, rhs)

        t_solution = time.time() - t   ## TODO 

    elif solver_type == "sparse":
        t = time.time()   ## TODO

        # create spare matrix
        matrix = scipy.sparse.csr_matrix(
            scipy.sparse.diags([l, d, r], [-1, 0, 1]))   ## TODO 

        # solve
        solution = scipy.sparse.linalg.spsolve(matrix, rhs)  ## TODO 

        t_solution = time.time() - t  ## TODO 

    # crate full solution (including boundary nodes)
    full_sol = np.zeros(N + 1)
    full_sol[0] = solution_left
    full_sol[1:-1] = solution
    full_sol[-1] = solution_right

    # plot
    if plot_freq != 0:
        graph(full_sol, x, uexact, xL, xR)

    # compute error
    true_sol = uexact(x)
    err = full_sol - true_sol
    err_max = np.max(np.abs(err))

    print('Error in Max norm:\t %3.2e\n' % err_max)
    print('Solved in:\t\t %3.2e seconds\n' % t_solution)

    return err_max, t_solution

# The following function can be used for getting a visualization of the asymptotic
# computational cost for the dense linear equation system solves studied in Exercise 1.1 (d).
def plot_loglog_scaling(N_vec, t_solution_vec):
    """
    Creates a log-log plot of runtimes compared to an O(N^3) reference line.
    """
    # Calculate the O(N^3) reference line and align it with the last data point
    # so that it can be visually compared well with the measured data in the plot.
    expected_order = 3
    C = t_solution_vec[-1] / (N_vec[-1]**expected_order)
    t_ref_N3 = C * (N_vec**expected_order)

    # Initialize plot
    plt.figure(3)
    
    # Plot measured data (log-log scale)
    plt.loglog(N_vec, t_solution_vec, 'ro-', label='Measured Runtime $t_{sol}$', linewidth=2, markersize=4)
    
    # Plot O(N^3) reference line
    plt.loglog(N_vec, t_ref_N3, 'k--', label=r'Reference $\mathcal{O}(N^3)$', linewidth=1.5)

    # Axis labels, title, and layout
    plt.xlabel('Grid Size ($N$)')
    plt.ylabel('Runtime (seconds)')
    
    plt.legend()

    # Optional: Save plot as an image
    plt.savefig('results/loglog_plot.png')
    
    # Display plot
    plt.show()



if __name__ == '__main__':
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")

    assert len(sys.argv) == 2, "No choice of testcase specified. Should be either 'const' or 'sin'. "
    choice = sys.argv[1]

    # read in test problem:
    testproblem = get_testproblem(choice)

    # read in problem parameters:
    parameters = define_default_parameters()

    # call driver
    if parameters["Nrefine"] < 0:
        raise Exception("Stop in main. Nrefine negative!")

    errLmax_vec = np.zeros(parameters["Nrefine"] + 1)
    t_solution_vec = np.zeros(parameters["Nrefine"] + 1)
    N_vec = np.zeros(parameters["Nrefine"] + 1)

    # call the driver routine for different grid sizes
    N = parameters["N"]
    for k in range(parameters["Nrefine"] + 1):
        [errLmax, t_solution] = my_driver(testproblem, parameters, N)

        N_vec[k] = N
        errLmax_vec[k] = errLmax
        t_solution_vec[k] = t_solution

        N = N * 2
    
    # The following line can be uncommented for Exercise 1.1 (d) to get a visualization
    # of the asymptotic computational cost for the dense linear equation system solves
    #plot_loglog_scaling(N_vec, t_solution_vec)

    # compute convergence rate
    rateLmax = np.diff(np.log(errLmax_vec)) / np.diff(np.log(1. / N_vec))

    # write results to file
    with open("results/error.txt", "w") as f:
        f.write('\nLmax error:\n')
        f.write('%i \t %5.3e \t NaN\n' % (N_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e \t %3.2f\n' %
                    (N_vec[i], errLmax_vec[i], rateLmax[i - 1]))

    with open("results/time.txt", "w") as f:
        f.write('\nN time:\n')
        for i in range(0, parameters["Nrefine"] + 1):
            f.write('%i \t %5.3e\n' % (N_vec[i], t_solution_vec[i]))

    # write results to file for use in latex table
    with open("results/error_latex.txt", "w") as f:
        f.write('\\begin{tabular}{ccc}\n')
        f.write('\\hline N  & Lmax-err & Lmax-ord \\\\ \n\\hline \n')
        f.write('%i & %5.3e & -- \\\\ \n' %
                (N_vec[0], errLmax_vec[0]))
        for i in range(1, parameters["Nrefine"] + 1):
            f.write('%i & %5.3e & %3.2f \\\\ \n' % (
                N_vec[i], errLmax_vec[i], rateLmax[i - 1]))
        f.write("\\hline\n")
        f.write('\\end{tabular}\n')

