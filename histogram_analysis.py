import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread("image.jpg")

# Check if image loaded
if img is None:
    print("Error: Image not found!")
    exit()

# Convert BGR to RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Display image
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis("off")

# Plot histogram
plt.subplot(1, 2, 2)

colors = ('r', 'g', 'b')

for i, color in enumerate(colors):
    hist = cv2.calcHist([img_rgb], [i], None, [256], [0, 256])
    plt.plot(hist, color=color)

plt.title("RGB Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Number of Pixels")

plt.tight_layout()
plt.show()
plt.savefig("histogram_output.png")