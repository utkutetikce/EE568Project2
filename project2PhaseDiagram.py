import matplotlib.pyplot as plt
import numpy as np

# Format: {Slot Number: ('Phase', Polarity)}
#top is inner respect to outer stator
coils_top = {
    1: ('A', 1), 2: ('C', 1), 3: ('A', 1),
    4: ('C', 1), 5: ('A', 1), 6: ('C', 1),
    7: ('B', 1), 8: ('C', 1), 9: ('B', 1),
    10: ('C', 1), 11: ('B', 1), 12: ('A', 1),
    13: ('B', 1), 14: ('A', 1), 15: ('B', 1)
}
#bot is outer respect to outer stator
coils_bot = {
    1: ('B', -1), 2: ('A', -1), 3: ('C', -1),
    4: ('A', -1), 5: ('C', -1), 6: ('A', -1),
    7: ('C', -1), 8: ('B', -1), 9: ('C', -1),
    10: ('B', -1), 11: ('C', -1), 12: ('B', -1),
    13: ('A', -1), 14: ('B', -1), 15: ('A', -1)
}
# Colors
colors = {'A': 'red', 'B': 'blue', 'C': 'magenta'}

#Geometric parameters
R_out = 10.0  # Outer stator radius
R_so = 7.5  # Slot outer radius
R_mid = 5.8  # Top/Bottom layer separator line radius
R_i = 4.2  # Bore radius (inner hole)
N_slots = 15
slot_angle = 360 / N_slots
slot_width = 11  # Width of the slots in degrees

#Setup the plot
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_aspect('equal')
ax.axis('off')  # Hide axes for a clean diagram

#  Draw the main green stator body
# draw a large green circle first
outer_circle = plt.Circle((0, 0), R_out, color='#00E800', ec='black', linewidth=1.5)
ax.add_patch(outer_circle)

#  Generate the inner white cutout (Bore + Slots)
# By drawing a complex white polygon over the green circle, we create the teeth
inner_x = []
inner_y = []

for i in range(N_slots):
    theta_center = i * slot_angle

    # Calculate angles for this specific tooth and slot
    theta_start_tooth = theta_center - slot_angle / 2
    theta_end_tooth = theta_center - slot_width / 2
    theta_start_back = theta_end_tooth
    theta_end_back = theta_center + slot_width / 2

    #  Tooth inner face
    t_tooth = np.linspace(theta_start_tooth, theta_end_tooth, 10)
    inner_x.extend(R_i * np.cos(np.radians(t_tooth)))
    inner_y.extend(R_i * np.sin(np.radians(t_tooth)))

    #  Slot left wall (going outward)
    inner_x.append(R_so * np.cos(np.radians(theta_end_tooth)))
    inner_y.append(R_so * np.sin(np.radians(theta_end_tooth)))

    #  Slot outer back arc (the bottom of the U-shape)
    t_back = np.linspace(theta_start_back, theta_end_back, 10)
    inner_x.extend(R_so * np.cos(np.radians(t_back)))
    inner_y.extend(R_so * np.sin(np.radians(t_back)))

    #  Slot right wall (going inward)
    inner_x.append(R_i * np.cos(np.radians(theta_end_back)))
    inner_y.append(R_i * np.sin(np.radians(theta_end_back)))

# Close the polygon by connecting the last point to the first
inner_x.append(inner_x[0])
inner_y.append(inner_y[0])

# Draw the white cutout to reveal the green teeth
ax.fill(inner_x, inner_y, color='white', ec='black', linewidth=1.5)

# Populate Slots with Dividers and Text
for i in range(N_slots):
    slot_num = i + 1
    theta_center = i * slot_angle

    # Draw curved layer separator line in the middle of the slot
    t_sep = np.linspace(theta_center - slot_width / 2, theta_center + slot_width / 2, 10)
    ax.plot(R_mid * np.cos(np.radians(t_sep)), R_mid * np.sin(np.radians(t_sep)),
            color='black', linewidth=1.2)

    # Calculate text rotation to align radially (like the reference)
    rot = theta_center - 90

    # Top layer
    bot_phase, bot_pol = coils_bot[slot_num]
    bot_label = f"{'-' if bot_pol == -1 else ''}{bot_phase}"

    # Bottom layer
    top_phase, top_pol = coils_top[slot_num]
    top_label = f"{'-' if top_pol == -1 else ''}{top_phase}"

    # Draw Slot Number (Inside the bore)
    rad_num = R_i - 0.7
    ax.text(rad_num * np.cos(np.radians(theta_center)),
            rad_num * np.sin(np.radians(theta_center)),
            str(slot_num), color='#333366',
            ha='center', va='center', fontsize=12, style='italic', weight='bold')

    # Draw Top Layer Label (Inner slot region)
    rad_top = (R_i + R_mid) / 2
    ax.text(rad_top * np.cos(np.radians(theta_center)),
            rad_top * np.sin(np.radians(theta_center)),
            top_label, color=colors[top_phase],
            ha='center', va='center', fontsize=11,
            style='italic', weight='bold', rotation=rot)

    # Draw Bottom Layer Label (Outer slot region)
    rad_bot = (R_mid + R_so) / 2
    ax.text(rad_bot * np.cos(np.radians(theta_center)),
            rad_bot * np.sin(np.radians(theta_center)),
            bot_label, color=colors[bot_phase],
            ha='center', va='center', fontsize=11,
            style='italic', weight='bold', rotation=rot)

plt.tight_layout()
plt.show()