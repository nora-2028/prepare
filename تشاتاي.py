
Noura ,:
import cv2
import matplotlib.pyplot as plt

# Read RGB Image
img = cv2.imread("image.jpg")

# Convert BGR to RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Convert to Gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Solarization for values <128
solar = gray.copy()
solar[solar < 128] = 255 - solar[solar < 128]

# Display images
plt.figure()

plt.subplot(1,3,1)
plt.imshow(img_rgb)
plt.title("RGB Image")

plt.subplot(1,3,2)
plt.imshow(gray, cmap='gray')
plt.title("Gray Image")

plt.subplot(1,3,3)
plt.imshow(solar, cmap='gray')
plt.title("Solarization")

plt.show()

import cv2
import matplotlib.pyplot as plt

# Read two images
x1 = cv2.imread("image1.jpg",0)
x2 = cv2.imread("image2.jpg",0)

# Make images same size
x1 = cv2.resize(x1,(256,256))
x2 = cv2.resize(x2,(256,256))

# Operations
y1 = x1 + 2*x2
y2 = (x1/2) + (x2 + 128)
y3 = 255 - x2
y4 = cv2.bitwise_or(x1,x2)

# Display results in one figure
plt.figure()

plt.subplot(2,3,1)
plt.imshow(x1,cmap='gray')
plt.title("X1")

plt.subplot(2,3,2)
plt.imshow(x2,cmap='gray')
plt.title("X2")

plt.subplot(2,3,3)
plt.imshow(y1,cmap='gray')
plt.title("x1 + 2x2")

plt.subplot(2,3,4)
plt.imshow(y2,cmap='gray')
plt.title("(x1/2)+(x2+128)")

plt.subplot(2,3,5)
plt.imshow(y3,cmap='gray')
plt.title("255-x2")

plt.subplot(2,3,6)
plt.imshow(y4,cmap='gray')
plt.title("OR")

plt.show()