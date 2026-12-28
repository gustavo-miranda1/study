"""
Numerical Mathematics for Engineers II WS 26/27
Homework 04 Exercise 4.3
Neumann boundary conditions - numerical experiments
"""

# import needed libraries and packages:

import numpy as np
import pandas as pd
from scipy.linalg import norm
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve

def getBVP(N,f,g1,g2):
    """
    Computes the matrix Lh and the right-hand side fh for the given 1D BVP
    with grid size h=1/(N+1), right-hand side f, and Neumann boundary values 
    g1 and g2.
    """
    
    # step size and grid
    h = 1./N
    xh = np.linspace(0,1,N+1)

    # Initialize right hand side for discrete system
    fh = f(xh)

    # Assemble discrete approximation of second derivative
    lower_diag = np.ones(N)
    upper_diag = lower_diag
    main_diag = np.concatenate(([-1.],np.concatenate((-2*np.ones(N-1),[-1.]))))
    diagonals = [lower_diag, main_diag, upper_diag]
    D2 = 1/h**2*sp.diags(diagonals, [-1, 0, 1], shape=(N+1, N+1),  format="csr")

    # Determine Lh
    Lh = -D2

    # Adapt fh to account for the boundary conditions:
    fh[0] = -g1/h
    fh[-1] = g2/h
    
    return Lh, fh

def solve_extended_system(N,Lh,fh):
    """
    Assembles the extended system and returns its solution uh_extended.
    """
    
    # Assemble matrix of extended system
    vecones = np.ones((N+1,1))
    Lhext_first = sp.hstack((Lh,vecones), format="csr")
    Lhext_second = np.hstack((vecones.T,np.zeros((1,1))))
    Lhext = sp.vstack((Lhext_first,Lhext_second), format="csr")
    
    # Assemble right-hand side of extended system
    extended_fh = np.concatenate((fh,[0.]))
    
    # Compute solution of extended system
    extended_uh = spsolve(Lhext,extended_fh)
    
    return extended_uh

if __name__ == "__main__":

    # Inhomogeneity
    f = lambda x : -12*x

    # Neumann boundary values
    g1 = -1
    g2 = 5

    # Exact solution of BVP
    u = lambda x : 2*np.power(x,3)-x

    # Set minimum and maximum level for interior points N = 2^p - 1
    min_p = 2
    max_p = 9

    # initialization of arrays containing the Lagrange multipliers (lambda values), errors, 
    # and orders of convergence, respectively:
    lambda_values = np.zeros(max_p-min_p+1)
    errors = np.zeros(max_p-min_p+1)
    EOC_p = np.zeros(max_p-min_p)

    # vector containing numbers of cells:
    N = np.power(2,np.arange(min_p,max_p+1))

    # corresponding step sizes
    step_sizes = 1.0/N

    # iterate over the refinement levels
    for i in range(min_p,max_p+1):
        current_N = N[i-min_p]
        # Get coefficient matrix and right-hand side
        Lh, fh = getBVP(current_N,f,g1,g2)
        # Compute solution of extended system
        extended_uh = solve_extended_system(current_N,Lh,fh)
        lambda_values[i-min_p] = extended_uh[-1]
        uh = extended_uh[:-1]
        # Current grid
        xh = np.linspace(0,1,current_N+1)
        # Restriction of exact solution to current grid
        restricted_u = u(xh)
        # Calculate the error in the infinity norm
        errors[i-min_p] = norm(uh-restricted_u,np.inf)
        if i>min_p:
            # Calculate the experimental order of convergence
            log_error_difference = np.log(errors[i-min_p])-np.log(errors[i-min_p-1])
            log_step_size_difference = np.log(step_sizes[i-min_p])-np.log(step_sizes[i-min_p-1])
            EOC_p[i-min_p-1] = log_error_difference/log_step_size_difference

    # Put all results to be summarized in the table into one array
    EOC_p_for_table = np.hstack((['-'],EOC_p))
    listOfResults = np.vstack((lambda_values,errors,EOC_p_for_table))

    # prepare arrays for names of table rows and columns:
    pValues = np.arange(min_p, max_p+1) # refinement levels
    pValues_strings = ['p='+str(pValues[i]) for i in range(max_p-min_p+1)]
    rowStrings = ['lambda','error','EOC']

    # Print the table
    print('Results:')
    print(pd.DataFrame(listOfResults,columns=pValues_strings,index=rowStrings))