import numpy as np
import pyaudio
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Constants for audio stream
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

# Initialize PyAudio
p = pyaudio.PyAudio()

# Open audio stream
stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

# Visualization setup
fig, ax = plt.subplots()
fig.patch.set_facecolor('black')  # Set background color
ax.set_facecolor('black')  # Set axes background

x = np.linspace(0, RATE // 2, CHUNK // 2 + 1)
line, = ax.plot(x, np.zeros(CHUNK // 2 + 1), lw=2, color='cyan')  # Thicker line
gradient = ax.fill_between(x, np.zeros_like(x), color='cyan', alpha=0.5)  # Initial gradient

# Remove axes for a clean look
ax.set_xlim(0, RATE // 2)
ax.set_ylim(0, 10000)  # Adjust based on expected magnitude
ax.axis('off')  # Hide the axes


def update(frame):
    global gradient  # Declare gradient as global to modify it
    # Read data from the stream
    data = np.frombuffer(stream.read(CHUNK), dtype=np.int16)
    # Perform FFT
    fft = np.abs(np.fft.rfft(data))
    
    # Update line
    line.set_ydata(fft)
    
    # Update gradient
    gradient.remove()  # Remove the old gradient
    gradient = ax.fill_between(x, fft, color='cyan', alpha=0.5)  # Add new gradient
    
    return line, gradient

# Create animation
ani = FuncAnimation(fig, update, interval=50)
plt.show()

# Clean up
stream.stop_stream()
stream.close()
p.terminate()
