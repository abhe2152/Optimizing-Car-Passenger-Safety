
#(m1*a1) + (k1*v1) + (c1*x1) + (k2*(v1-v2)) + (c2(x1-x2)) = 0
#(m2*a2) + (k2*(v2-v1) + (c2*(x2-x1)) + (k3*(v2-v3) + (c3*(x2-x3)=0
#(m3*a3) + (k3*(v3-v2) + (c3*(x3-x2)) + (k4*(v3-v4) + (c4*(x3-x4))=F*u
#(m4*a4) + (k4*(v4-v3) + (c4*(x4-x3)) + (k5*(v4-v5)) + (c5(x4-x5))=0

# F = mf * g
# mf= vehicle mass imposed on the front suspension
# assuming m1 = 15kg m2 = 275kg m3 = 655kg m4 = 70kg the total mass of the system is 1015kg so this will be our mf value
# 1015kg * 9.81m/s^2 = 9,957.15N


# u = 0.75 friction constant we pick of dry ashphalt friction with the front wheel

#m1/bumper zone is the mass of the very front of the car [set value]
#m2/engine zone is the mass of the middle of the car/over the wheel [set value]
#m3/vehicle body zone is the mass farthest into the car [set value]
#m4 is the mass of the passenger [set value of Avg Woman (70kg)]
#the v and a variables correspond to velocity and acceleration of each of the masses [changes in function]
#Initial velocity will be constant. Final velocity is 0. [v0 = 20.1168m/s]
#the k variables correspond to damping constants [Sweep]
#the c variables correspond to the string constants/stiffness [Sweep]

#HPC Head Performance Criterion - 
#HPC = (t1-t2)[(1/(t1-t2)(integral(t1 to t2) a4 dt]**2.5
#time steps of 0.001 seconds

