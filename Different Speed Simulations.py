
# ==========================================
# DIFFERENT SPEED SIMULATIONS
# ==========================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# MODEL PARAMETERS
# ==========================================

g = 9.81

vec_mass = 1550
hum_mass = 73.5

head_mass = 4.5
head_len = 0.0619
head_iner_cm = 0.0233
head_inertia = head_iner_cm + head_mass * head_len**2

seatbelt_k = 20000
seatbelt_c = 15000

neck_rot_k = 50.0
neck_rot_c = 1.5

dt = 0.0001
total_time = 0.5

time = np.arange(0, total_time + dt, dt)
num_steps = len(time)

deformation_limit = 0.62
acceleration_limit = 31.5

k_values = np.linspace(100000, 800000, 25)
c_values = np.linspace(0, 20000, 25)


# ==========================================
# CALCULATE HIC15
# ==========================================

def calculate_hic15(acceleration_g, dt):

    max_duration = 0.015
    max_steps = int(max_duration / dt)

    cumulative_area = np.zeros(len(acceleration_g))

    cumulative_area[1:] = np.cumsum(
        (acceleration_g[:-1] + acceleration_g[1:])
        * 0.5 * dt
    )

    highest_hic = 0

    for interval_steps in range(1, max_steps + 1):

        duration = interval_steps * dt

        average_acceleration = (
            cumulative_area[interval_steps:]
            - cumulative_area[:-interval_steps]
        ) / duration

        hic_values = (
            duration * average_acceleration**2.5
        )

        highest_hic = max(
            highest_hic,
            np.max(hic_values)
        )

    return highest_hic


# ==========================================
# CRASH SIMULATION
# ==========================================

def simulate_crash(k1, c1, initial_speed):

    # Vehicle motion
    vehicle_x = np.zeros(num_steps)
    vehicle_v = np.zeros(num_steps)
    vehicle_a = np.zeros(num_steps)

    # Body motion
    body_x = np.zeros(num_steps)
    body_v = np.zeros(num_steps)
    body_a = np.zeros(num_steps)

    # Head rotation
    theta = np.zeros(num_steps)
    omega = np.zeros(num_steps)
    alpha = np.zeros(num_steps)

    # Initial velocities
    vehicle_v[0] = initial_speed
    body_v[0] = initial_speed

    # Time integration
    for i in range(num_steps - 1):

        # Seatbelt extension and relative velocity
        belt_extension = body_x[i] - vehicle_x[i]

        relative_velocity = body_v[i] - vehicle_v[i]

        # Force from the seatbelt on the body
        belt_force_body = (
            -seatbelt_k * belt_extension
            -seatbelt_c * relative_velocity
        )

        # Equal and opposite force on the vehicle
        belt_force_vehicle = -belt_force_body

        # Crumple-zone spring and damper forces
        crumple_force = (
            -k1 * vehicle_x[i]
            -c1 * vehicle_v[i]
        )

        # Vehicle acceleration
        vehicle_a[i] = (
            crumple_force + belt_force_vehicle
        ) / vec_mass

        # Body acceleration
        body_a[i] = belt_force_body / hum_mass

        # Head rotational forces
        inertial_torque = (
            -head_mass * head_len
            * body_a[i] * np.cos(theta[i])
        )

        spring_torque = -neck_rot_k * theta[i]

        damping_torque = -neck_rot_c * omega[i]

        # Angular acceleration
        alpha[i] = (
            inertial_torque
            + spring_torque
            + damping_torque
        ) / head_inertia

        # Update velocities
        vehicle_v[i + 1] = (
            vehicle_v[i] + vehicle_a[i] * dt
        )

        body_v[i + 1] = (
            body_v[i] + body_a[i] * dt
        )

        omega[i + 1] = (
            omega[i] + alpha[i] * dt
        )

        # Update positions using updated velocities
        vehicle_x[i + 1] = (
            vehicle_x[i] + vehicle_v[i + 1] * dt
        )

        body_x[i + 1] = (
            body_x[i] + body_v[i + 1] * dt
        )

        theta[i + 1] = (
            theta[i] + omega[i + 1] * dt
        )

    # Calculate acceleration at the final time step
    belt_extension = body_x[-1] - vehicle_x[-1]

    relative_velocity = body_v[-1] - vehicle_v[-1]

    belt_force_body = (
        -seatbelt_k * belt_extension
        -seatbelt_c * relative_velocity
    )

    belt_force_vehicle = -belt_force_body

    crumple_force = (
        -k1 * vehicle_x[-1]
        -c1 * vehicle_v[-1]
    )

    vehicle_a[-1] = (
        crumple_force + belt_force_vehicle
    ) / vec_mass

    body_a[-1] = belt_force_body / hum_mass

    inertial_torque = (
        -head_mass * head_len
        * body_a[-1] * np.cos(theta[-1])
    )

    spring_torque = -neck_rot_k * theta[-1]

    damping_torque = -neck_rot_c * omega[-1]

    alpha[-1] = (
        inertial_torque
        + spring_torque
        + damping_torque
    ) / head_inertia

    # Head center of mass position
    head_x = body_x + head_len * np.sin(theta)

    head_y = head_len * np.cos(theta)

    # Calculate head acceleration
    head_ax = np.gradient(
        np.gradient(head_x, dt), dt
    )

    head_ay = np.gradient(
        np.gradient(head_y, dt), dt
    )

    # Resultant head acceleration in g
    head_acceleration_g = (
        np.sqrt(head_ax**2 + head_ay**2) / g
    )

    # Calculate design measurements
    max_deformation = np.max(vehicle_x)

    peak_head_acceleration = np.max(head_acceleration_g)

    hic15 = calculate_hic15(head_acceleration_g, dt)

    max_head_rotation = (
        np.max(np.abs(theta)) * 180 / np.pi
    )

    return {
        "k1": k1,
        "c1": c1,
        "HIC15": hic15,
        "Max Deformation": max_deformation,
        "Peak Head Acceleration": peak_head_acceleration,
        "Max Head Rotation": max_head_rotation
    }


# ==========================================
# CRASH SPEED COMPARISON (KM/H)
# ==========================================

speed_values = [35, 55, 65, 62.8]

results_by_speed = {}

print("\nCRASH SPEED COMPARISON")
print("======================")

for speed_kmh in speed_values:

    print(f"\nRunning simulations at {speed_kmh} km/h...")

    # Convert km/h to m/s
    initial_speed = speed_kmh / 3.6

    results_list = []

    # Run all stiffness and damping combinations
    for k1 in k_values:
        for c1 in c_values:

            result = simulate_crash(
                k1, c1, initial_speed
            )

            results_list.append(result)

    # Convert results into a DataFrame
    results_df = pd.DataFrame(results_list)

    # Classify each design
    classifications = []

    for _, row in results_df.iterrows():

        deformation_exceeded = (
            row["Max Deformation"] > deformation_limit
        )

        acceleration_exceeded = (
            row["Peak Head Acceleration"] > acceleration_limit
        )

        if deformation_exceeded and acceleration_exceeded:
            classifications.append("Both limits exceeded")

        elif deformation_exceeded:
            classifications.append("Displacement limit exceeded")

        elif acceleration_exceeded:
            classifications.append("Acceleration limit exceeded")

        else:
            classifications.append("Acceptable")

    results_df["Classification"] = classifications

    # Count acceptable designs
    acceptable_count = sum(
        results_df["Classification"] == "Acceptable"
    )

    total_designs = len(results_df)

    acceptable_percentage = (
        acceptable_count / total_designs * 100
    )

    print(
        f"Acceptable designs: "
        f"{acceptable_count}/{total_designs}"
    )

    print(
        f"Acceptable percentage: "
        f"{acceptable_percentage:.1f}%"
    )

    # Save results
    results_df.to_csv(
        f"crash_results_speed_{speed_kmh}_kmh.csv",
        index=False
    )

    # Store results
    results_by_speed[speed_kmh] = results_df


# ==========================================
# PRINT SPEED COMPARISON
# ==========================================

print("\nSUMMARY OF CRASH SPEED RESULTS")
print("==============================")

for speed_kmh, results_df in results_by_speed.items():

    acceptable_count = sum(
        results_df["Classification"] == "Acceptable"
    )

    acceptable_percentage = (
        acceptable_count / len(results_df) * 100
    )

    print(
        f"{speed_kmh} km/h: "
        f"{acceptable_count}/625 acceptable "
        f"({acceptable_percentage:.1f}%)"
    )


# ==========================================
# REGIME MAPS
# ==========================================

colors = {
    "Displacement limit exceeded": "red",
    "Acceleration limit exceeded": "blue",
    "Both limits exceeded": "purple",
    "Acceptable": "green"
}

for speed_kmh, results_df in results_by_speed.items():

    plt.figure(figsize=(10, 7))

    for classification, color in colors.items():

        subset = results_df[
            results_df["Classification"] == classification
        ]

        plt.scatter(
            subset["k1"],
            subset["c1"],
            color=color,
            label=classification,
            s=25
        )

    # Create deformation grid
    deformation_grid = results_df.pivot(
        index="c1",
        columns="k1",
        values="Max Deformation"
    )

    # Create acceleration grid
    acceleration_grid = results_df.pivot(
        index="c1",
        columns="k1",
        values="Peak Head Acceleration"
    )

    # Draw deformation boundary
    plt.contour(
        deformation_grid.columns,
        deformation_grid.index,
        deformation_grid.values,
        levels=[deformation_limit],
        colors="black",
        linewidths=2
    )

    # Draw acceleration boundary
    plt.contour(
        acceleration_grid.columns,
        acceleration_grid.index,
        acceleration_grid.values,
        levels=[acceleration_limit],
        colors="black",
        linewidths=2,
        linestyles="dashed"
    )

    plt.xlabel("Crumple Zone Stiffness (N/m)")
    plt.ylabel("Crumple Zone Damping (N·s/m)")

    plt.title(
        f"Crash Regime Map at {speed_kmh} km/h"
    )

    plt.legend(loc="lower left")
    plt.grid(alpha=0.2)
    plt.tight_layout()
    plt.show()


# ==========================================
# HIC15 HEATMAPS
# ==========================================

for speed_kmh, results_df in results_by_speed.items():

    hic_grid = results_df.pivot(
        index="c1",
        columns="k1",
        values="HIC15"
    )

    plt.figure(figsize=(10, 7))

    plt.contourf(
        hic_grid.columns,
        hic_grid.index,
        hic_grid.values,
        levels=20,
        cmap="viridis"
    )

    plt.colorbar(label="HIC15")

    plt.xlabel("Crumple Zone Stiffness (N/m)")
    plt.ylabel("Crumple Zone Damping (N·s/m)")

    plt.title(
        f"HIC15 Heatmap at {speed_kmh} km/h"
    )

    plt.tight_layout()
    plt.show()


# ==========================================
# ACCEPTABLE DESIGNS VS CRASH SPEED
# ==========================================

speed_list = []
percentage_list = []

for speed_kmh, results_df in results_by_speed.items():

    acceptable_count = sum(
        results_df["Classification"] == "Acceptable"
    )

    percentage = (
        acceptable_count / len(results_df) * 100
    )

    speed_list.append(speed_kmh)
    percentage_list.append(percentage)

# Sort speeds so the graph runs left to right
sorted_results = sorted(
    zip(speed_list, percentage_list)
)

speed_list = [item[0] for item in sorted_results]
percentage_list = [item[1] for item in sorted_results]

plt.figure(figsize=(9, 6))

plt.plot(
    speed_list,
    percentage_list,
    marker="o",
    linewidth=2
)

plt.xlabel("Initial Crash Speed (km/h)")
plt.ylabel("Acceptable Designs (%)")

plt.title("Effect of Crash Speed on Acceptable Designs")

plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
