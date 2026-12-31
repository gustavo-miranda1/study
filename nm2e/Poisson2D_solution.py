"""
Numerical Mathematics for Engineers II WS 26/27
Homework 05 Exercise 5.3
2D Poisson equation - Solution 
"""

import matplotlib.pyplot as plt
import numpy as np
import scipy
import os
from matplotlib import cm

# Define the test problem:
# only -u''(x) = f(x)


def get_testproblem(right_hand_side):
    testproblem = {}

    # xL, xR, yL, yR : domain [xL,xR] x [yL,yR]
    testproblem["xL"] = 0.0
    testproblem["xR"] = 1.0
    testproblem["yL"] = 0.0
    testproblem["yR"] = 1.0

    # choice
    testproblem["choice"] = right_hand_side
    
    # right-hand-side function and exact solution
    if (right_hand_side == "poly"):
        testproblem["f"] = lambda x,y: -6.*x**3.*y-6.*x*y**3+12.*x*y
        testproblem["uexact"] = lambda x, y: x * y - x * y**3 - x**3 * y + x**3 * y**3
    elif (right_hand_side == "sin"):
        testproblem["f"] = lambda x,y: 10.*np.pi**2*np.sin(3.*np.pi*x)*np.sin(np.pi*y)
        testproblem["uexact"] = lambda x, y: np.sin(3. * np.pi * x) * np.sin(np.pi * y)
    else:
        raise Exception(
            'Stop in testproblem. Choice of right-hand side does not exist')

    return testproblem



# Set parameters for solving the problem
def define_default_parameters():
    parameters = {}

    # nrefine: how many refinements do we do?
    parameters["Nrefine"] = 3

    # N: number of cells (on coarsest grid)
    parameters["N"] = 40

    # plot_freq: how often do we plot?
    parameters["plot_freq"] = 0

    return parameters

# plot computed and exact solution
def graph(solution_full, X_full, Y_full):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Plot the surface
    surfaceplot = ax.plot_surface(X_full, Y_full, np.reshape(solution_full, (N+1,N+1)), cmap=cm.jet)

    # Add colorbar to the plot
    fig.colorbar(surfaceplot, shrink=0.7, aspect=20, pad=0.1)

    # Add labels to the plot
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlabel('approximate solution u')

    plt.title(f'Solution Poisson problem', fontweight='bold')
    plt.show()

def get_mesh(N, xL, xR, yL, yR): 
    ### TODO 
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


def get_matrix_rhs(N, h, X, Y, f):
    ### TODO 
    # Assemble the reduced matrix using the Kronecker product
    S = scipy.sparse.diags([1, -2, 1], [-1, 0, 1], shape=(N-1, N-1), format="csr")
    I = scipy.sparse.identity(N-1)
    Lh = -1 /(h**2) * (scipy.sparse.kron(S, I) + scipy.sparse.kron(I, S))
    
    # Initialize right hand side for the discrete system 
    # Since the Dirichlet B.C are homogeneous, rhs = source
    fh_matrix = f(X, Y)

    # Transform fh into a vector
    fh = np.reshape(fh_matrix, ((N-1)**2, 1))
    
    return Lh, fh 

def my_driver(testproblem, parameters, N):
    # Extract problem information
    xL = testproblem["xL"]
    xR = testproblem["xR"]
    yL = testproblem["yL"]
    yR = testproblem["yR"]
    f = testproblem["f"]
    uexact = testproblem["uexact"]
    plot_freq = parameters["plot_freq"]

    # We assume that the domain is square
    assert np.isclose(xR-xL, yR-yL)

    # Grid generation
    h, X, Y, X_full, Y_full = get_mesh(N, xL, xR, yL, yR)

    # Assemble the reduced matrix and the right-hand side 
    Lh, fh =  get_matrix_rhs(N, h, X, Y, f)

    # Create the full solution array including boundary values
    uh = np.zeros((N+1,N+1))

    # Solve the linear equation system
    solution = scipy.sparse.linalg.spsolve(Lh, fh)
    
    # Update the approximate solution uh at the inner grid points
    uh[1:-1,1:-1] = np.reshape(solution, (N-1, N-1))

    # plot
    if plot_freq != 0:
        graph(uh, X_full, Y_full)

    # compute error
    true_sol = uexact(X_full,Y_full)
    err_max = np.max(np.abs(uh - true_sol))

    print('Error in Max norm:\t %3.2e\n' % err_max)

    return err_max

# Main file for solving the 2D Poisson equation -u''(x) = f(x)
# With homogeneous Dirichlet B.C. 

if __name__ == '__main__':
    if not os.path.exists("results"):
        os.makedirs("results")
    print("")

    # Choose test problem:
    #
    # Options:
    # 'poly': polynomial right-hand-side function
    # 'sin': sine right-hand-side function
    right_hand_side = 'poly'

    # read in test problem:
    testproblem = get_testproblem(right_hand_side)

    # read in problem parameters:
    parameters = define_default_parameters()

    # call driver
    if parameters["Nrefine"] < 0:
        raise Exception("Stop in main. Nrefine negative!")

    errLmax_vec = np.zeros(parameters["Nrefine"] + 1)
    N_vec = np.zeros(parameters["Nrefine"] + 1)

    # call the driver routine for different grid sizes
    N = parameters["N"]
    for k in range(parameters["Nrefine"] + 1):
        errLmax = my_driver(testproblem, parameters, N)

        N_vec[k] = N
        errLmax_vec[k] = errLmax

        N = N * 2

    # plot convergence curve 
    if (parameters["Nrefine"]>0):
        plt.loglog(N_vec, errLmax_vec, "x-", label="max error")
        plt.loglog(N_vec, np.power(N_vec,-2), "--", color='black', label="$1/N^2$")
        plt.grid()
        plt.legend()
        plt.xlabel("$N$")
        plt.savefig("results/cv_curve_"+right_hand_side+".png")
        plt.show()


