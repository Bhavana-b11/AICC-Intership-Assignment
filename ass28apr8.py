# Assignment: Image Filter Lab
# Date: 08/04/2026

import cv2

# Step 1: Load image (replace 'sample.jpg' with your file)
image = cv2.imread("filter.png")

if image is None:
    print("❌ Image not found. Check filename and path!")
else:
    # Step 2: Convert to Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 3: Apply Blur
    blur = cv2.GaussianBlur(image, (7,7), 0)

    # Step 4: Edge Detection
    edges = cv2.Canny(image, 100, 200)

    # Step 5: Show results
    cv2.imshow("Original", image)
    cv2.imshow("Grayscale", gray)
    cv2.imshow("Blurred", blur)
    cv2.imshow("Edges", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
