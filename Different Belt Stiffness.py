
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# ==========================================
# FIXED PARAMETERS
# ==========================================

# Vehicle and person
g = 9.81
vec_mass = 1550
hum_mass = 73.5

head_mass = 4.5
head_len = 0.0619
head_iner_cm = 0.0233

# Parallel-axis theorem
head_inertia = head_iner_cm + head_mass * head_len**2

# Seatbelt damping stays fixed
seatbelt_c = 15000

# Neck
neck_rot_k = 50.0
neck_rot_c = 1.5

# Initial vehicle speed
vi = 55 / 3.6


# ==========================================
# SIMULATION SETTINGS
# ==========================================

dt = 0.0001
total_time = 0.5

time = np.arange(0, total_time + dt, dt)
num_steps = len(time)


# ==========================================
# SAFETY LIMITS
# ==========================================

deformation_limit = 0.62
acceleration_limit = 31.5


# ==========================================
# PARAMETERS BEING SWEPT
# ==========================================

# Crumple-zone stiffness and damping
k_values = np.linspace(100000, 800000, 25)
c_values = np.linspace(0, 20000, 25)

# Seatbelt stiffness values being compared
seatbelt_k_values = [10000, 20000, 40000]


# ==========================================
# HIC15 CALCULATION
# ==========================================

def calculate_hic15(acceleration_g, dt):

    max_duration = 0.015
    max_steps = int(max_duration / dt)

    # Cumulative trapezoidal integration
    cumulative_area = np.zeros(len(acceleration_g))

    cumulative_area[1:] = np.cumsum(
        (acceleration_g[:-1] + acceleration_g[1:])
        * 0.5 * dt
    )

    highest_hic = 0.0

    # Check all time intervals up to 15 milliseconds
    for interval_steps in range(1, max_steps + 1):

        duration = interval_steps * dt

        average_acceleration = (
            cumulative_area[interval_steps:]
            - cumulative_area[:-interval_steps]
        ) / duration

        hic_values = duration * average_acceleration**2.5

        highest_hic = max(
            highest_hic,
            np.max(hic_values)
        )

    return highest_hic


# ==========================================
# CRASH SIMULATION
# ==========================================

def simulate_crash(k1, c1, seatbelt_k):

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
    vehicle_v[0] = vi
    body_v[0] = vi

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
        inertial_torque + spring_torque + damping_torque
    ) / head_inertia

    # ======================================
    # HEAD CENTER OF MASS POSITION
    # ======================================

    head_x = body_x + head_len * np.sin(theta)

    head_y = head_len * np.cos(theta)

    # Numerically calculate head acceleration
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

    # ======================================
    # CALCULATE DESIGN MEASUREMENTS
    # ======================================

    max_deformation = np.max(vehicle_x)

    peak_head_acceleration = np.max(head_acceleration_g)

    hic15 = calculate_hic15(head_acceleration_g, dt)

    max_head_rotation = np.max(np.abs(theta)) * 180 / np.pi

    return {
        "k1": k1,
        "c1": c1,
        "HIC15": hic15,
        "Max Deformation": max_deformation,
        "Peak Head Acceleration": peak_head_acceleration,
        "Max Head Rotation": max_head_rotation
    }


# ==========================================
# RUN SEATBELT STIFFNESS COMPARISONS
# ==========================================

results_by_belt_k = {}

print("Starting seatbelt stiffness comparisons...")

for belt_k_value in seatbelt_k_values:

    print("\nRunning seatbelt stiffness:", belt_k_value)

    results = []

    # Run all crumple-zone combinations
    for k1 in k_values:

        for c1 in c_values:

            result = simulate_crash(k1, c1, belt_k_value)

            # Determine which limits are exceeded
            deformation_failure = (
                result["Max Deformation"] > deformation_limit
            )

            acceleration_failure = (
                result["Peak Head Acceleration"] > acceleration_limit
            )

            # Classify the design
            if deformation_failure and acceleration_failure:

                classification = "Both limits exceeded"

            elif deformation_failure:

                classification = "Displacement limit exceeded"

            elif acceleration_failure:

                classification = "Acceleration limit exceeded"

            else:

                classification = "Acceptable"

            result["Classification"] = classification

            results.append(result)

    # Convert results to a DataFrame
    results_df = pd.DataFrame(results)

    # Store results for this seatbelt stiffness
    results_by_belt_k[belt_k_value] = results_df

    # Save results to a separate CSV file
    results_df.to_csv(
        f"crash_results_seatbelt_k_{belt_k_value}.csv",
        index=False
    )

    print("Total simulations:", len(results_df))

    print("\nClassification counts:")
    print(results_df["Classification"].value_counts())

    # Find the acceptable design with the lowest HIC15
    acceptable_designs = results_df[
        results_df["Classification"] == "Acceptable"
    ]

    if len(acceptable_designs) > 0:

        best_design = acceptable_designs.loc[
            acceptable_designs["HIC15"].idxmin()
        ]

        print("\nLowest HIC15 acceptable design:")
        print(best_design)

    else:

        print("\nNo design met both limits.")


print("\nAll seatbelt comparisons complete!")


# ==========================================
# REGIME MAP COLORS
# ==========================================

colors = {
    "Displacement limit exceeded": "red",
    "Acceleration limit exceeded": "blue",
    "Both limits exceeded": "purple",
    "Acceptable": "green"
}


# ==========================================
# FUNCTION TO CREATE A REGIME MAP
# ==========================================

def make_regime_map(results_df, belt_k_value):

    deformation_grid = results_df.pivot(
        index="c1",
        columns="k1",
        values="Max Deformation"
    )

    acceleration_grid = results_df.pivot(
        index="c1",
        columns="k1",
        values="Peak Head Acceleration"
    )

    plt.figure(figsize=(11, 8))

    # Plot colored simulation points
    for classification, color in colors.items():

        subset = results_df[
            results_df["Classification"] == classification
        ]

        plt.scatter(
            subset["k1"],
            subset["c1"],
            color=color,
            label=classification,
            s=35,
            alpha=0.8,
            zorder=2
        )

    # Deformation boundary
    deformation_contour = plt.contour(
        deformation_grid.columns,
        deformation_grid.index,
        deformation_grid.values,
        levels=[deformation_limit],
        colors="black",
        linewidths=2.5,
        linestyles="solid",
        zorder=3
    )

    # Acceleration boundary
    acceleration_contour = plt.contour(
        acceleration_grid.columns,
        acceleration_grid.index,
        acceleration_grid.values,
        levels=[acceleration_limit],
        colors="black",
        linewidths=2.5,
        linestyles="dashed",
        zorder=3
    )

    plt.clabel(
        deformation_contour,
        fmt={deformation_limit: "Deformation = 0.62 m"},
        inline=True,
        fontsize=9
    )

    plt.clabel(
        acceleration_contour,
        fmt={acceleration_limit: "Acceleration = 31.5 g"},
        inline=True,
        fontsize=9
    )

    plt.xlabel("Spring Stiffness, k1 (N/m)")
    plt.ylabel("Damping Coefficient, c1 (N·s/m)")

    plt.title(
        f"Crash Regime Map: Seatbelt Stiffness = {belt_k_value:,} N/m"
    )

    # Classification legend
    point_legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="w",
            markerfacecolor=color,
            markersize=8,
            label=classification
        )
        for classification, color in colors.items()
    ]

    first_legend = plt.legend(
        handles=point_legend,
        loc="lower left"
    )

    plt.gca().add_artist(first_legend)

    # Boundary legend
    boundary_legend = [
        Line2D(
            [0], [0],
            color="black",
            linewidth=2.5,
            linestyle="solid",
            label="Deformation boundary"
        ),
        Line2D(
            [0], [0],
            color="black",
            linewidth=2.5,
            linestyle="dashed",
            label="Acceleration boundary"
        )
    ]

    plt.legend(
        handles=boundary_legend,
        loc="lower right"
    )

    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


# ==========================================
# CREATE ALL THREE REGIME MAPS
# ==========================================

for belt_k_value in seatbelt_k_values:

    make_regime_map(
        results_by_belt_k[belt_k_value],
        belt_k_value
    )


# ==========================================
# HIC15 MAP FOR BASELINE SEATBELT
# ==========================================

# Use the original seatbelt stiffness of 20,000 N/m
results_df = results_by_belt_k[20000]

hic_grid = results_df.pivot(
    index="c1",
    columns="k1",
    values="HIC15"
)

plt.figure(figsize=(10, 7))

contour = plt.contourf(
    hic_grid.columns,
    hic_grid.index,
    hic_grid.values,
    levels=20,
    cmap="viridis"
)

plt.colorbar(
    contour,
    label="HIC15"
)

plt.xlabel("Spring Stiffness, k1 (N/m)")
plt.ylabel("Damping Coefficient, c1 (N·s/m)")

plt.title("HIC15 Across the Crash Design Space (Baseline Seatbelt)")

plt.tight_layout()
plt.show()
