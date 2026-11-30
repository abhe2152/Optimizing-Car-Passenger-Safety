
# ==========================================
# CRASH SPEED COMPARISON (KM/H)
# ==========================================

# Speeds we want to investigate
speed_values = [35, 55, 65, 62.8]

# Store results for each speed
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

            result = simulate_crash(k1, c1, initial_speed)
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

    print(f"Acceptable designs: {acceptable_count}/{total_designs}")
    print(f"Acceptable percentage: {acceptable_percentage:.1f}%")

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
