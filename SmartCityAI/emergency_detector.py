import numpy as np
import matplotlib.pyplot as plt

# Simulate 50 time steps
time_steps = np.arange(0, 50)
temperature = np.random.normal(40, 10, size=50)
voltage = np.random.normal(230, 15, size=50)
vehicle_detected = np.random.choice([0, 1], size=50, p=[0.8, 0.2])

# Emergency detection logic
emergency = []
for t, v, veh in zip(temperature, voltage, vehicle_detected):
    if t > 60 or v < 200 or veh == 1:
        emergency.append(1)
    else:
        emergency.append(0)

# Plot output
plt.figure(figsize=(10, 5))
plt.plot(time_steps, emergency, label='Emergency Signal (1=ON)', linewidth=2)
plt.plot(time_steps, temperature, label='Temperature (°C)', linestyle='--')
plt.plot(time_steps, voltage, label='Voltage (V)', linestyle='--')
plt.plot(time_steps, vehicle_detected, label='Ambulance Detected (1=Yes)', linestyle=':')
plt.title('Edge AI-Based Emergency Detection')
plt.xlabel('Time Steps')
plt.ylabel('Sensor Values / Emergency Signal')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
