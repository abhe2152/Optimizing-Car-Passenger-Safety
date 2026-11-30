# What's Our Crash Limit?

We explore how different vehicle crumple zone designs impact occupant safety in a head on collision. We looked at front end deformation displacement, passenger head acceleration, and how these variables change when the stiffness and dampers of the crumple zone are adjusted. The ultimate goal is to find the boundaries of the stiffness and damping values of a car for a person to have an acceptable head acceleration and not be crushed by the car.

# Results
## Regime Map of Acceptable Ranges
<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/5daa797d-f550-477e-b7ae-00fd2a7cd358" />


## HIC15
<img width="941" height="690" alt="image" src="https://github.com/user-attachments/assets/720c2299-4cbd-401f-9b71-fd2360268921" />


## How the Model Works:

We represent the vehicle and passenger as a lumped-mass spring-damper system where the vehicle and occupant are masses connected by springs and dampers.

The model includes:

  - **Vehicle mass - modeling a 2001 Subaru Outback.**
  - **The crumple zone spring and amper, represeitng the resitance to deformation and is the dissapation of energy in a crash.**
  - **Occupant body mass that is connected to the vehicle trhough a seatbelt spring an damper.**
  - **A seperate head mass that roates forward about the neck. The head inertia and neck spring and damper effect how the head responds to the crash.**

We started the vehicle at 55 km/h and simulate the first 0.5 seconds of the collision where the most damage to the car and person would theoretically occur.

## How the Code Works
First, we set the fixed parameters:
- **Fixed parameters: defining the masses of the vechile and passenger, the head properties, the seatbelt and neck properties, initial velocity, and the simulation time settings.**
- **calculate_hic15: Using the head acceleration over time we can calculate the Head Injury Criterion which checks time intervals up to 15 milliseconds and finds the highest HIC15 value. We are using a value of 700 as a comparision point. A value of 700 is a commonly used HIC15 limit for vehicle safety standards. All tested cases were below this value.**
- **simulate_crash: this runs one crash simulation for a given crumple-zone stiffness (k1) and damping coefficient (c1). it calculates the forces, accelerations, velocites, positions, and head rotation throughout the collision. It then finds the maximum deformation, peak head acceleration, HIC15, and maximum head rotation.**
- **Parameter sweep: The code runs 625 simulations uisng 25 different stifffness values and 25 different damping values. The results from each simulation are collected.**
- **Classification: Each simulation result is compared against the deforamtion limit of 0.62m and a head acceleration limit of 31.5 g. Each design is classified as acceptable or exceeding on or both of the limits.**
- **Regime Map: It plots every simulation as a dot with its color representing its classification. The black lines represent the boundaries of where the deformation and accleration limits are reached.**



We change k and c of the car’s crumple zone and see how this impacts the other variables. We then measure the success by looking at if the acceleration is below 31.5g and if the displacement is below 0.62m. We also measure the HIC15 to measure the risk of head injury. These may not be standard comparison values but should still demonstrate the situation and risks fairly accurately according to the sources listed.

The regime map has one dot for every simulation and the color shows whether it meets one, two, or none of the design limits. 
The HIC15 graph was a final check to make sure that in each scenario the HIC15 value was below 700 which is another variable that indicates human survival. All of the tested cases were below this limit which is a good sign for survival of the passenger.

