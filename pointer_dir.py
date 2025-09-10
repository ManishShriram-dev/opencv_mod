import cv2 as cv
import numpy as np
import math
img = cv.imread("C://Users//M.Manish Shriram//AppData//Roaming//JetBrains//PyCharmCE2023.1//scratches//arrow.jpg")

if img is None:
    print("Error: Could not read the image. Check if 'arrow.jpeg' exists and is in the correct path.")
else:
    gr = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    cr = cv.goodFeaturesToTrack(gr, 7, 0.01, 5)
    cr = np.int64(cr)
    l=[]
    for i in cr:
        x, y = i.ravel()
        cv.circle(img, (x, y), 5, (0, 255, 0), -1)
        l.append([x,y])
    cv.imshow('img', img)
    cv.waitKey(0)
    cv.destroyAllWindows()
    min=0
    max=10000000000000
    l1=l
    for i in l:
        if i[0]>=min:
            min=i[0]
            minx=i
        if i[0]<=max:
            max=i[0]
            maxx=i
    l1.remove(minx)
    l1.remove(maxx)
    #distance
    sumz,sumv=0,0
    for i in l1:
        sumz=math.sqrt(((i[0]-minx[0])**2)+((i[1]-minx[1])**2))
        sumz+=sumz
        sumv = math.sqrt(((i[0] - maxx[0]) ** 2) + ((i[1] - maxx[1]) ** 2))
        sumv += sumv
    if sumv>sumz:
        print("right")
    else:
        print("left")
