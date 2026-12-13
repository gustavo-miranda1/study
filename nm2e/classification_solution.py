"""
Numerical Mathematics for Engineers II WS 26/27
Homework 03 Exercise 3.3
Type classification of second-order PDEs
"""

# import needed libraries and packages:
import numpy as np

def getPDEType(A, b):
    
    # if A is not symmetric, take the symmetric part of A:
    if np.linalg.norm(A-A.T)!=0:
        A = 0.5*(A+A.T)
        
    # dimension of domain of the PDE:
    n = b.size
    
    # compute eigenvalues of the diffusion matrix:
    eigenvalues = np.linalg.eigvals(A)
    
    # determine numbers of positive, negative, and zero eigenvalues:
    nPositiveEigenvalues = np.sum(eigenvalues>0)
    nNegativeEigenvalues = np.sum(eigenvalues<0)
    nZeroEigenvalues = np.sum(eigenvalues==0)
    
    # initialize t by 0:
    t=0
    
    if nPositiveEigenvalues==n or nNegativeEigenvalues==n:
        # if all eigenvalues are positive or all eigenvalues are negative, then the PDE is elliptic
        t=1
    elif nPositiveEigenvalues==n-1 and nNegativeEigenvalues==1 or nNegativeEigenvalues==n-1 and nPositiveEigenvalues==1:
        # if n-1 eigenvalues are positive and one eigenvalue is negative or vice versa, then the PDE is hyperbolic
        t=3
    elif (nPositiveEigenvalues==n-1 or nNegativeEigenvalues==n-1) and nZeroEigenvalues==1:
        if np.linalg.matrix_rank(np.concatenate((A,b),axis=1))==n:
            # the following conditions needs to be satisfied for the PDE to be parabolic:
            # 1) one eigenvalue is zero
            # 2) n-1 eigenvalues are positive or n-1 eigenvalues are negative
            # 3) rank([A b]) = n
            t=2
    return t