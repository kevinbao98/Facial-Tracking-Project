# Facial Tracker

A real-time face-tracking system built with Python and OpenCV. It detects a face in a camera feed and drives servos over WiFi, using an ESP32, so a camera mount follows the face.

## Features

- Real-time face detection and tracking with OpenCV
- PID control for smooth, stable servo motion (including yaw)
- Wireless servo control through an ESP32 over WiFi
- Live plotting of PID values for tuning and debugging

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Main loop: captures camera frames, detects the face, computes the error, and sends servo commands |
| `pid_controller.py` | PID controller that turns the face's offset from frame center into servo speed commands |
| `pid_graph_plotter.py` | Plots PID values (P, I, D, output) in real time for tuning |
| `wifi_servo_transmitter.py` | Sends servo commands to the ESP32 over WiFi |

## How It Works

1. `main.py` grabs a frame from the camera.
2. A face is detected, and its offset from the frame center is computed.
3. `pid_controller.py` converts that offset into a servo speed command.
4. `wifi_servo_transmitter.py` sends the command to the ESP32, which moves the servos.
5. `pid_graph_plotter.py` visualizes the controller's behavior.

## Requirements

- Python 3.x
- OpenCV (`opencv-python`)
- `matplotlib` (for the graph plotter)
- An ESP32 on the same WiFi network, connected to your servos

## Getting Started

```bash
git clone https://github.com/<your-username>/facial-tracker.git
cd facial-tracker
pip install opencv-python matplotlib
python main.py
```

Set the ESP32's IP address in `wifi_servo_transmitter.py` before running.

## Known Issues

- Sending the speed command from `main.py` can block the camera feed and the yaw PID values. Moving the network send to a separate thread or using non-blocking sockets should fix this.

## Roadmap

- [ ] Fix the blocking command send
- [ ] Add pitch (tilt) tracking, if not already present
- [ ] Add ESP32 firmware to the repo
