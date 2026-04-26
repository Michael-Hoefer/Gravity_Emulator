# -*- coding: utf-8 -*-
"""
Gravity Emulator

Simulates multiple gravity bodies.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
%matplotlib qt

def gravityForce(m1, m2, r):
    ''' Inputs:
        m1: Mass of body 1 in kg
        m2: Mass of body 2 in kg
        r: Distance between mass bodies in m
        
        Output:
        Gravitational force between bodies
    '''
    G = 6.674*10**-11 # N*m^2/kg^2
    return G*m1*m2/r**2

# User input
numBodies = 2 # number of bodies to simulate
tf = 30 # final simulation time

# Create time array
dt = 0.001 # time step
t = np.linspace(0, tf, int(tf/dt+1))

# Initialize position array "X": X(body, axis, time)
X = np.zeros((numBodies, 2, len(t)))

# Instanteous velocity
dX = np.zeros((numBodies, 2))

# Instantaneous accelerations
ddX = np.zeros((numBodies, 2))

# Instantaneous force
F = np.zeros((numBodies, 2))

# Mass range to vary
m_range = [1e10, 1e18]

# Randomly sample kinematics
X_range = 500 # +/- meters
dX_range = 500 # +/- meters/second

# Sample body masses
m = np.random.uniform(m_range[0], m_range[1], numBodies)

# Sample initial position
X[:, :, 0] = np.random.uniform(-X_range, X_range, [numBodies, 2]) # x-axis

# Sample initial velocity
dX = np.random.uniform(-dX_range, dX_range, [numBodies, 2])

# Begin time-integration

# Initialize arrays
Fx = np.zeros(numBodies-1)
Fy = np.zeros(numBodies-1)


tStepInt = 100
X2Plot = np.zeros((numBodies, 2,int((len(t)-1)/tStepInt + 1)))
t2Plot = np.zeros(int((len(t)-1)/tStepInt + 1))

plotIdx = 0
tstep = 0
for i in range(0, len(t)):

    # (1) Integrate for velocity
    dX = ddX*dt + dX
    
    # (2) Integrate for position
    if i == 0:
        pass
        # Do nothing
    else:
        X[:,:,i] = dX*dt + X[:,:,i-1]

    
    # (1) Calculate acceleration on each body
    for j in range(0, len(m)):

        # For each body, we need to compute the force from other bodies
        idx = 0
        k = j + 1 # index used to find other bodies
        while idx < numBodies-1:
            
            # We will circle around the array
            if k > numBodies-1: k = 0
            
            # Calculate distance between bodies c = sqrt(a^2 + b^2)
            r = np.sqrt((X[j,0,i] - X[k,0,i])**2 + (X[j,1,i] - X[k,1,i])**2)

            # Magnitude of gravitational force
            F0 = gravityForce(m[j], m[k], r)
            
            # Direction in which vector acts
            theta = np.arctan2(X[k,1,i]- X[j,1,i], X[k,0,i]- X[j,0,i])
            
            # Parition force into x-y-components
            Fx[idx] = F0*np.cos(theta)
            Fy[idx] = F0*np.sin(theta)
            
            # while-loop controllers and indices
            k += 1
            idx += 1
            
        # Sum forces in x-y-directions
        F[j,0] = sum(Fx)
        F[j,1] = sum(Fy)
        
        # Compute acceleration a = F/m
        ddX[j,:] = F[j,:]/m[j]
        
    if tstep % tStepInt == 0:
        X2Plot[:,:,plotIdx] =  X[:,:,i]
        t2Plot[plotIdx] = t[i]
        plotIdx += 1
    tstep += 1

'''    
for i in range(0, numBodies):
    
    plt.plot(X[i,0,:], X[i,1,:])

# 3. Customize the plot (optional but recommended)
plt.xlabel("X-axis Label")
plt.ylabel("Y-axis Label")
plt.title("Simple Python Plot")
plt.xlim(-3000, 3000)
plt.ylim(-3000, 3000)
plt.grid(True) # Add gridlines

'''

# Plot Database
colors = ['r', 'g', 'b', 'c', 'm', 'y', 'k']

fig, ax = plt.subplots(nrows=1, ncols=1)

# set limit for x and y axis
ax.set_ylim(-4000, 4000)
ax.set_xlim(-4000, 4000)




def animate(ii, numBodies, m):
    ax.clear()
    ax.set_ylim(-4000, 4000)
    ax.set_xlim(-4000, 4000)
    thisTitle = "Simulation Time = " + str(round(t2Plot[ii],2)) + " sec"
    plt.title(thisTitle)
    for jj in range(0, numBodies):
        ax.plot(X2Plot[jj,0,ii], X2Plot[jj,1,ii], marker='o',markersize=m[jj]/max(m)*10 ,linestyle = 'none', color=colors[jj])

# set ani variable to call the
# function recursively
anim = FuncAnimation(fig, animate, fargs=[numBodies,m], interval=1, cache_frame_data=False)
print("Done.")