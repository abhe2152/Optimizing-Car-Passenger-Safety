# What's Our Crash Limit?

We explore how different vehicle crumple zone designs impact occupant safety in a head on collision. We looked at front end deformation displacement, passenger head acceleration, and how these variables change when the stiffness and dampers of the crumple zone are adjusted. The ultimate goal is to find the boundaries of the stiffness and damping values of a car for a person to have an acceptable head acceleration and not be crushed by the car.

# Results
## Regime Map of Acceptable Ranges
<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/c7acd80c-0957-46b5-9a0b-f4faefe8a120" />

## HIC15
<img width="941" height="690" alt="image" src="https://github.com/user-attachments/assets/720c2299-4cbd-401f-9b71-fd2360268921" />


## How the Model Works:

We represent the vehicle and passenger as a lumped-mass spring-damper system where the vehicle and occupant are masses connected by springs and dampers.

The model includes:

  - **ebr**


We are representing the vehicle and passenger as masses connected by springs and dampers. There is the vehicle mass (a 2001 Subaru Outback is the model car), the c and k values, the passengers mass, the seatbelt spring and damper, and the head and neck model to see how much the neck can resist the crash motion.

We change k and c of the car’s crumple zone and see how this impacts the other variables. We then measure the success by looking at if the acceleration is below 31.5g and if the displacement is below 0.62m. We also measure the HIC15 to measure the risk of head injury. These may not be standard comparison values but should still demonstrate the situation and risks fairly accurately according to the sources listed.

The regime map has one dot for every simulation and the color shows whether it meets one, two, or none of the design limits. 
The HIC15 graph was a final check to make sure that in each scenario the HIC15 value was below 700 which is another variable that indicates human survival. All of the tested cases were below this limit which is a good sign for survival of the passenger.

