# Crumple Zone Range and Human Safety Balance
Project Goal:
Explore how different vehicle crumple zone designs impact occupant safety in a head on collision. We want to look at how much the front end deforms/displaces, the acceleration of the passengers head, and how those variables change when we adjust the stiffness and dampers of the vehicle's crumple zone.

# Ultimate Question:
What are the boundaries of the stiffness and damping values of a car for the person to have an acceptable head acceleration and not be crushed by the car?

## Model:
We are representing the vehicle and passenger as masses connected by springs and dampers. There is the vehicle mass (a 2001 Subaru Outback is the model car), the c and k values, the passengers mass, the seatbelt spring and damper, and the head and neck model to see how much the neck can resist the crash motion.

We change k and c of the car’s crumple zone and see how this impacts the other variables. We then measure the success by looking at if the acceleration is below 31.5g and if the displacement is below 0.62m. We also measure the HIC15 to measure the risk of head injury. These may not be standard comparison values but should still demonstrate the situation and risks fairly accurately according to the sources listed.

Graphs:
The regime map has one dot for every simulation and the color shows whether it meets one, two, or none of the design limits. 
The HIC15 graph makes sure that the value is always below 700 which it seems to be for all cases.

End Goal:
Finding the range of crumple zone designs that allow a person to theoretically survive the acceleration and crush of the car. This lets us know how a person could be safe but possibly limit the damage to the vehicle too.


<img width="1089" height="790" alt="image" src="https://github.com/user-attachments/assets/c7acd80c-0957-46b5-9a0b-f4faefe8a120" />
