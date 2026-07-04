import matplotlib.pyplot as plt

# Data from your simulation
thickness = [1, 2, 3, 4, 5, 6, 8, 10, 15, 16, 18]
voc = [1041, 1047, 1049, 1050, 1050, 1050, 1050, 1050, 1050, 1051, 1051]
jsc = [22.33, 23.17, 23.58, 23.8, 23.92, 23.99, 24.07, 24.13, 24.68, 25.35, 25.35]
ff = [88.51, 88.4, 88.35, 88.61, 88.62, 88.62, 88.63, 88.64, 88.63, 88.63, 88.63]
eff = [20.58, 21.43, 21.84, 22.13, 22.26, 22.33, 22.41, 22.46, 22.98, 23.6, 23.6]

# Create figure and subplots
fig, axs = plt.subplots(2, 2, figsize=(12, 8))

# Plot Voc
axs[0, 0].plot(thickness, voc, 'o-', color='blue', linewidth=1.5)
axs[0, 0].set_title('Open-Circuit Voltage ($V_{oc}$)')
axs[0, 0].set_ylabel('$V_{oc}$ (mV)')
axs[0, 0].grid(True, linestyle='--', alpha=0.7)

# Plot Jsc
axs[0, 1].plot(thickness, jsc, 's-', color='red', linewidth=1.5)
axs[0, 1].set_title('Short-Circuit Current ($J_{sc}$)')
axs[0, 1].set_ylabel('$J_{sc}$ ($mA/cm^2$)')
axs[0, 1].grid(True, linestyle='--', alpha=0.7)

# Plot FF (Note the y-axis scaling here is important as FF is very stable)
axs[1, 0].plot(thickness, ff, '^-', color='green', linewidth=1.5)
axs[1, 0].set_title('Fill Factor (FF)')
axs[1, 0].set_ylabel('FF (%)')
axs[1, 0].set_xlabel('Base Thickness ($\mu m$)')
axs[1, 0].grid(True, linestyle='--', alpha=0.7)

# Plot Efficiency
axs[1, 1].plot(thickness, eff, 'd-', color='purple', linewidth=1.5)
axs[1, 1].set_title('Efficiency ($\eta$)')
axs[1, 1].set_ylabel('Eff (%)')
axs[1, 1].set_xlabel('Base Thickness ($\mu m$)')
axs[1, 1].grid(True, linestyle='--', alpha=0.7)

# Proper spacing to prevent overlapping
plt.tight_layout(pad=3.0)

plt.show()