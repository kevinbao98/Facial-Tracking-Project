import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.lines import Line2D
import pyautogui
import numpy as np
import pandas as pd

class Plotter:
    def __init__(self, ax, maxt=2, dt=0.01): # maxt is the maximum time window for the plot, dt is the time step for the animation
        screenWidth, screenHeight = pyautogui.size()
        self.ax = ax
        self.dt = dt
        self.maxt = maxt # maximum time window for the plot
        self.tdata = [0] # time data list initialized with 0
        self.xdata = [0] # x data list initialized with 0   
        self.ydata = [0] # y data list initialized with 0
        self.x_line = Line2D(self.tdata, self.xdata, color='blue') # create a line object with the initial data
        self.y_line = Line2D(self.tdata, self.ydata, color='red') # create a line object with the initial data
        self.ax.add_line(self.x_line) # add the line to the axes
        self.ax.add_line(self.y_line) # add the line to the axes
        self.ax.set_ylim(-.1, screenWidth + 100)
        self.ax.set_xlim(0, self.maxt)
        self.ax.set_xlabel('time (s)')
        self.ax.set_ylabel('Mouse X position (pixels)')

    def update(self, loc):
        x_loc, y_loc = loc
        lastt = self.tdata[-1]
        """
        TO DO:
        - Add functionality to save the recorded mouse positions to an Excel file after the animation ends to include all recorded positions at all times.
        """
        
        if lastt >= self.tdata[0] + self.maxt:  # reset the arrays for the next time window
            self.ax.set_xlim(0, self.maxt + self.maxt)
            self.ax.figure.canvas.draw()

        # This slightly more complex calculation avoids floating-point issues
        # from just repeatedly adding `self.dt` to the previous value.
        t = self.tdata[0] + len(self.tdata) * self.dt

        self.tdata.append(t)
        self.xdata.append(x_loc)
        self.ydata.append(y_loc)
        self.x_line.set_data(self.tdata, self.xdata)
        self.y_line.set_data(self.tdata, self.ydata)
        return self.x_line, self.y_line,
    
    def save_data(self, filename="mouse_positions.xlsx"):
        """Save the recorded mouse positions to an Excel file."""
        data = {
            "Time (s)": self.tdata,
            "Mouse X Position (pixels)": self.xdata,
            "Mouse Y Position (pixels)": self.ydata
        }
        df = pd.DataFrame(data)
        df.to_excel(filename, index=False)
        print(f"Data saved to {filename}") 

def mouse_position():
    """Return the current mouse X position."""
    while True:
        x_position, y_position = pyautogui.position()
        # print(f"Mouse position: x={x_position}, y={y_position}")
        yield x_position, y_position

if __name__ == "__main__":

    fig, ax = plt.subplots()
    plot = Plotter(ax)

    # pass a generator, plot.update, in "mouse_position" to produce data for the update func
    """
    NOTE:
    - (frame) mouse_position() is a generator that defines the source of data that feeds the update animation loop.
        - yield keyword is used to create a generator that retains its state between calls, so it will give the next mouse position each time it is called.
    - (func) plot.update - recieves current item from mouse_position() and modifies plot artist. It returns an interable of the modified artist(s) to be redrawn.
    """
    ani = animation.FuncAnimation(fig, plot.update, mouse_position, interval=50,
                                blit=True, save_count=100)
    plt.show()
    plot.save_data("mouse_positions.xlsx")  # Save the recorded mouse positions to an Excel file after the animation ends

    # ..tags:: animation, plot-type: line