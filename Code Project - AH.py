
#(m1*a1) + (k1*v1) + (c1*x1) + (k2*(v1-v2)) + (c2(x1-x2)) = 0
#(m2*a2) + (k2*(v2-v1) + (c2*(x2-x1)) + (k3*(v2-v3) + (c3*(x2-x3)=0
#(m3*a3) + (k3*(v3-v2) + (c3*(x3-x2)) + (k4*(v3-v4) + (c4*(x3-x4))=F*u
#(m4*a4) + (k4*(v4-v3) + (c4*(x4-x3)) + (k5*(v4-v5)) + (c5(x4-x5))=0

# F = mf * g
# mf= vehicle mass imposed on the front suspension
# assuming m1 = 15kg m2 = 275 kg m3 = 655 kg m4 = 77.5 kg the total mass of the system is 1022.5 kg
# for this simulation we are assuming that the percentage of the vehciles weight that is supported by the 
#front suspension is 55%. That means mf = 562.4 kg. Note this is and estimate and would actually depend on the vehicles weight
#distribution and passenger position.

# u = friction constant we pick of dry ashphalt friction with the front wheel

#m1/bumper zone is the mass of the very front of the car [Variable, with a default value]
#m2/engine zone is the mass of the middle of the car/over the wheel [Variable, with a default value.]
#m3/vehicle body zone is the mass farthest into the car [Variable, with a default value]
#m4 is the mass of the passenger [Avg Woman (77.5 kg), Avg Man (90.6kg), Two different constants]
#the v and a variables correspond to velocity and acceleration of each of the masses [Variables]
# Initial velocity will be constant. Final velocity is 0. 
#the k variables correspond to damping constants [Variables]
#the c variables correspond to the string constants/stiffness [Variables]

#HPC Head Performance Criterion - 
HPC = (t1-t2)[(1/(t1-t2)(integral(t1 to t2) a4 dt]**2.5
time steps of 0.001 seconds

