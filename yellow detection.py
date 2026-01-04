import cv2
from PIL import Image #to draw bounding box for our colored object
from exc import get_bounds
yellow= [0,255,255] #BGR CODE FOR YELLOW
cap=cv2.VideoCapture(0)
while cap.isOpened():
    ret,frame=cap.read()
    if not ret:
        break
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
    lower,upper=get_bounds(yellow)
    hsv_im=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv_im,lower,upper) # we are getting all the pixels whose values in between lower and upper in hsv_im
    mask_im=Image.fromarray(mask) #converting our image (numpy) to PILO.if we convert into pilo we can call the function getbbox
    bound_box=mask_im.getbbox()
    print(bound_box) #to check if it is working or not
    if bound_box is not None:
        x1,y1,x2,y2=bound_box
        cv2.rectangle(frame,(x1,y1),(x2,y2),(255,0,0),2)
    cv2.imshow('web cam',frame)
cv2.destroyAllWindows()