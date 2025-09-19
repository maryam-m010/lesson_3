#basic utility functions - 2
import cv2

a = cv2.imread("tomato.png")
cv2.imshow("tomatos", a)
cv2.waitKey(0)

b = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
cv2.imshow("tomatos", b)
cv2.waitKey(0)

(row, col) = a.shape[0:2] #extracts the number of rows(height) and columns(width) of image

for i in range(row):
    for j in range(col):
        a[i,j] = sum(a[i,j]) * 0.33 #dividingby3(because of r,g,b)
cv2.imshow("grayscale", a)
cv2.waitKey(0)

c = cv2.imread("image1.png")
(row, col) = c.shape[0:2]
d = cv2.getRotationMatrix2D((col/2, row/2), 45, 1)
e = cv2.warpAffine(c,d,(col, row)) #applies the transformation matrix d to the image c
cv2.imwrite("rotated.jpg", e)

f = cv2.imread("pikachu.png")
g = cv2.Canny(f, 100, 200) #100 - lower threshold, 200- upper threshold

cv2.imwrite("edges.png", g)

h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
cv2.imshow("hsv", h)
cv2.waitKey(0)

cv2.destroyAllWindows()