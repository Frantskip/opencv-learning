import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread('cat.png', 0)
# 2 显示图像
#2.1 opencv
# cv2.imshow('cat',img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# 2.2 matplotlib
# plt.imshow(img[:,:,::-1])
# plt.show()
# plt.imshow(img,cmap=plt.cm.gray)
# plt.show()

# 3 图像报错
cv2.imwrite("../cat_gray.jpg", img)

# k = cv2.waitKey(0)
# cv2.imwrite('cat2.png',img)
