from pid import PID


def simulate(steps=100, dt=0.05, setpoint=50.0):
    """Simulasi motor orde satu: kecepatan mengikuti sinyal kendali."""
    pid = PID(kp=1.2, ki=0.8, kd=0.01)
    speed = 0.0
    for i in range(steps):
        u = pid.update(setpoint, speed, dt)
        speed += (u - speed) * dt / 0.5
        if i % 10 == 0:
            print(f"t={i * dt:4.2f} s  kecepatan={speed:6.2f}  u={u:7.2f}")
    return speed


if __name__ == "__main__":
    simulate()
