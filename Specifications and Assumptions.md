## Specifications
Helpful note for some of the head and neck variables 
- **Inertia = how hard it is to start rotating.**
- **Stiffness = how hard it is to rotate away from the resting angle.**
- **Damping = how hard it is to rotate quickly.**

k = stiffness constant
c = damper constant

Set Parameters:
- **g = 9.8 m/s^2**
- **vehicle mass = 1550 kg the approximate weight of a 2001 Subaru Outback**
- **human mass = 73.5 kg  Using av US adult woman's weight of 78kg-4.5kg for head mass**
- **head mass = 4.5 kg**
- **head length from neck pivot to center of mass of the head = 0.0619 m**
- **head's rotational inertia about its center of mass = 0.0233 kg*m^2 We need to know how quickly the head rotates - how much the neck slows the head from snapping forwards. We need this to account for the head resistance to rotation and to calculate the HIC15 value.**
- **seatbelt k = 20000 N/m this is set for all graphs expect where changing this value is the point**
- **seatbelt c = 15000 N/m**
- **neck rotational k = 50.0 N*m/rad**
- **neck rotational c = 1.5 N*m*s/rad**

deformation limit = 0.62 m

head acceleration limit = 31.5 g


## Assumptions
- **The crumple zone is represented by one spring that slows down the acceleration of the mass of the passenger and vehicle.**
- **For all of our models there is only one passenger.**
- **It is a head on collision.**
- **We just look at the first five seconds of the crash to simplify the model and the first five seconds are when most of the damge happens to the person and vechile.**
