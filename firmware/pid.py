class PID:
    """Pengendali PID diskrit dengan batas keluaran dan anti-windup."""

    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")
        error = setpoint - measurement
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error

        integral = self.integral + error * dt
        output = self.kp * error + self.ki * integral + self.kd * derivative

        # Anti-windup (conditional integration): integrator ditahan jika
        # keluaran sudah jenuh dan error akan membuatnya makin jenuh.
        winding_up = (output > self.out_max and error > 0) or (
            output < self.out_min and error < 0
        )
        if winding_up:
            output = self.kp * error + self.ki * self.integral + self.kd * derivative
        else:
            self.integral = integral

        return max(self.out_min, min(self.out_max, output))
