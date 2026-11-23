## We will solve the 1D heat equation using implicit scheme

import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

## Define parameters
N = 100
L = 1.0
c = 1.0
dx = L/N
dt = 0.02

tmax = 2.0;
steps = tmax/dt

K = (c*dt)/dx

mainDiag = 1+(2*K*K)
lowerDiag = -K**2
upperDiag = -K**2

## Interior points
n = N - 1

## Create the diagonal matrix
A = np.zeros((n, n))

for i in range(n):
    A[i, i] = mainDiag
    if i+1 < n:
        A[i, i+1] = upperDiag
    if i-1 >= 0:
        A[i, i-1] = lowerDiag

## ICs
x = np.linspace(0, L, N+1)
u_prev = np.sin(2*np.pi*x/L)
v = np.full(N+1, 5.0)

## Fixed BCs
u_prev[0] = 0.0
u_prev[N] = 0.0

## First step formula
u = np.zeros(N+1)

for i in range(1, N):
    u[i] = u_prev[i] + dt*v[i] + 0.5 * K**2 * (
        u_prev[i+1] - 2.0*u_prev[i] + u_prev[i-1]
)

solutions = [u_prev.copy(), u.copy()]

## Main loop
for step in range(1,N):
    ## RHS
    rhs = 2*u[1:N] - u_prev[1:N]
    
    ## Solve A
    u_new = np.zeros(N+1)
    u_new[1:N] = np.linalg.solve(A, rhs)

    ## Enforce BCs
    u_new[0] = 0.0
    u_new[N] = 0.0

    u_prev = u.copy()
    u = u_new.copy()
    
    ## Save solutions
    if step % 10 == 0:
        solutions.append(u.copy())
    
## Plot
for i, solution in enumerate(solutions):
    plt.plot(x, solution, label=f"snapshot {i}")
plt.xlabel("Position x")
plt.ylabel("Displacement u")
plt.title("Implicit solution of the 1D wave equation")
plt.grid()
plt.show()


