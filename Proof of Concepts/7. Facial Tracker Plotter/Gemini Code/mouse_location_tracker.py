import time
import matplotlib.pyplot as plt
import pyautogui

# Enable safety feature (move mouse to any corner to abort)
pyautogui.FAILSAFE = True

# Lists to store X and Y coordinates
x_coords = []
y_coords = []

# Setup the live plot
plt.ion()
fig, ax = plt.subplots()
(line,) = ax.plot([], [], 'r-o', markersize=3)

# Set axis limits based on your screen resolution (e.g., 1920x1080)
screen_width, screen_height = pyautogui.size()
ax.set_xlim(0, screen_width)
ax.set_ylim(screen_height, 0)  # Invert Y axis to match screen coordinates
ax.set_title('Live Mouse Tracking')
ax.set_xlabel('X Position')
ax.set_ylabel('Y Position')

print('Tracking mouse... Move mouse to screen corner to stop.')

try:
  while True:
    # Get current mouse position
    x, y = pyautogui.position()

    x_coords.append(x)
    y_coords.append(y)

    # Update plot data
    line.set_xdata(x_coords)
    line.set_ydata(y_coords)

    # Redraw the plot
    fig.canvas.draw()
    fig.canvas.flush_events()

    # Short delay between samples (0.1 seconds)
    time.sleep(0.1)

except pyautogui.FailSafeException:
  print('\nFailsafe triggered. Stopping tracking.')

# Keep final plot open
plt.ioff()
plt.show()