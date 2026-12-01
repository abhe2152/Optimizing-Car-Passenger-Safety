# What's Our Crash Limit?

We explore how different vehicle crumple zone designs impact occupant safety in a head on collision. We looked at front end deformation displacement, passenger head acceleration, and how these variables change when the stiffness and dampers of the crumple zone are adjusted. The ultimate goal is to find the boundaries of the stiffness and damping values of a car for a person to have an acceptable head acceleration and not be crushed by the car.

# Results
## Regime Map of Acceptable Ranges

Our first simulation swept k and c values for the crumple zone with an initial crash speed of 55 km/h. This included 25 different k values ranging from 100,000 to 800,000 N/m and 25 different c values ranging from 0 to 20,000 N/m for a total of 625 simulations. The green dots represent the acceptable simulations decided by the fact the displacement did not exceed 0.62 meters and the head acceleration did not exceed 31.5 g.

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

We started the vehicle at 55 km/h and simulate the first 0.5 seconds of the collision where the most damage to the car and person would theoretically occur. The limit we set for the maximum deformation was 0.62 m and the peak head acceleration was 31.5 g.

## How the Code Works
First, we set the fixed parameters:
- **Fixed parameters: defining the masses of the vechile and passenger, the head properties, the seatbelt and neck properties, initial velocity, and the simulation time settings.**
- **calculate_hic15: Using the head acceleration over time we can calculate the Head Injury Criterion which checks time intervals up to 15 milliseconds and finds the highest HIC15 value. We are using a value of 700 as a comparision point. A value of 700 is a commonly used HIC15 limit for vehicle safety standards. All tested cases were below this value.** 
- **simulate_crash: this runs one crash simulation for a given crumple-zone stiffness (k1) and damping coefficient (c1). it calculates the forces, accelerations, velocites, positions, and head rotation throughout the collision. It then finds the maximum deformation, peak head acceleration, HIC15, and maximum head rotation.**
- **Parameter sweep: The code runs 625 simulations uisng 25 different stifffness values and 25 different damping values. The results from each simulation are collected.**
- **Classification: Each simulation result is compared against the deforamtion limit of 0.62m and a head acceleration limit of 31.5 g. Each design is classified as acceptable or exceeding on or both of the limits.**
- **Regime Map: It plots every simulation as a dot with its color representing its classification. The black lines represent the boundaries of where the deformation and accleration limits are reached.**

# What We Get From the Graphs:
Looking at the graph, we can visually see the balance between absorbing crash energy, limiting deformation, and reducing the occupant acceleration. We can also see that there are a range of stiffness and damper values that fall within this range meaning automotive engineers have room to adjust these variables for cost and other vehicle considerations while still keeping passengers safe.


# Now We Can Change Other Parameters and See How It Affects the Model

We now investigate how changing the seatbelt stiffness will affect passenger safety while keeping other variables constant. We tested the seatbelt stiffness value (defined by the k value of the seatbelt) at 10,000, 20,000, and 40,000 N/m. The origional seatbelt stiffness in the first graph was 20,000 N/m.

# Results:

<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/20ad44d0-4ec4-4c7a-9c6a-691ac7bb030a" />

<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/6fd12503-4de8-413c-bc99-a85833a48435" />

<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/c1373f25-3c5d-4d49-9d88-11c07caa08cb" />

# What Does It Mean?
Looking at the graphs, we can tell that the change in the seatbelt stiffness did not have a major effect on any zone of the graph. However, if we pull out some numbers, we can see that increasing seatbelt stiffness slightly decreased the number of acceptable crumple zone designs from 133 to 124 out of 625 scenarios. The average head acceleration increased from 24.27 g to 24.48 g. The deformation remained relatively the same.

Given this relatively small difference changing components of the seatbelt we will now look at other aspects of a crash that might have a larger impact.


# Comparing Crash Speeds
We are now changing a variable that we know will have a large impact on the number of simulations that pass both parameters, the crash speed. We looked at 35 km/h, 55 km/h (the original speed), 65 km/h, and 62.8 km/h. The final speed was chosen because that was found to be about the speed before there were no longer any acceptable simulations. 

## Results

<img width="989" height="690" alt="image" src="https://github.com/user-attachments/assets/d1f36a26-3b52-4190-b081-defa864b8862" />

<img width="989" height="690" alt="image" src="https://github.com/user-attachments/assets/2f440ae3-d9d1-4459-8db3-5cb061ccad29" />

<img width="989" height="690" alt="image" src="https://github.com/user-attachments/assets/6119f25b-6695-4a3a-93e6-1968161f0f55" />

<img width="989" height="690" alt="image" src="https://github.com/user-attachments/assets/86c9e7cd-8ea2-439c-a039-91ed76364af0" />


## Analysis of the Changing Crash Speed:

As expected, increasing the initial crash speed significantly reduces the number of designs that satisfy both the deformation and occupant acceleration limits. At 35 km/h the majority of the tests met both limits and the only limit surpassed was the displacement limit. At a speed above our model's initial speed of 55 km/h such as 65 km/h there are no longer any acceptable simulations. We increased the speed in steps of 1 mile per hour and at 39 mph which is 62.8 km/h only three of the simulations passed the tests. 

It makes sense that there is such a large effect on the limits when we increase speed because the relationship between kinetic energy and velocity. In the KE equation velocity is squared so it makes sense that increasing crash speed substantially increases the energy that now needs to be absorbed upon impact. In all simulations the HIC15 remained below 700 although it did increase as speed increased.

## Running It
We used python in Colab instead of VS code, so we didn't use commands to run.

### Order:

Code

Base Model Sweeping k and c.py

Different Belt Stiffness.py

Different Speed Simulations.py


