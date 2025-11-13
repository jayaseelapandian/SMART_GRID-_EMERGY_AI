import matplotlib.pyplot as plt
import random

STATE_NORMAL = 'GREEN'
STATE_WARNING = 'YELLOW'
STATE_EMERGENCY = 'RED'

def fsm_controller(emergency_signal_list):
    fsm_state_list = []

    for signal in emergency_signal_list:
        if signal == 1:
            state = STATE_EMERGENCY
        else:
            state = STATE_NORMAL
        fsm_state_list.append(state)

    return fsm_state_list

emergency_signal_list = [random.choice([0, 1]) for _ in range(50)]

fsm_states = fsm_controller(emergency_signal_list)

state_map = {'GREEN': 2, 'YELLOW': 1, 'RED': 0}
fsm_numeric = [state_map[state] for state in fsm_states]

plt.figure(figsize=(10, 4))
plt.plot(fsm_numeric, marker='o', linestyle='-', color='purple', label='FSM Output (0=RED, 1=YELLOW, 2=GREEN)')
plt.ylim(-1, 3)
plt.yticks([0, 1, 2], ['RED', 'YELLOW', 'GREEN'])
plt.xlabel("Time Steps")
plt.ylabel("FSM State")
plt.title("FSM Response to AI Emergency Signals")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

with open("test_input.txt", "w") as file:
    for value in emergency_signal_list:
        file.write(f"{value}\n")
