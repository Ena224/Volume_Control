import cv2
import pyautogui
import time
pyautogui.FAILSAFE=False
cap=cv2.VideoCapture(0)
time.sleep(2)
_,frame1=cap.read()
_,frame2=cap.read()
last_action_time=0
cooldown=0.25
while cap.isOpened():
    diff=cv2.absdiff(frame1,frame2)
    gray=cv2.cvtColor(diff,cv2.COLOR_BGR2GRAY)
    blur=cv2.GaussianBlur(gray,(5,5),0)
    _,thresh=cv2.threshold(blur,20,255,cv2.THRESH_BINARY)
    dilated=cv2.dilate(thresh,None,iterations=3)
    h,w,_=frame1.shape
    left_zone=dilated[:,:int(w*0.3)]
    right_zone=dilated[:,int(w*0.7):]
    left_motion=cv2.countNonZero(left_zone)
    right_motion=cv2.countNonZero(right_zone)
    sensitivity=5000
    current_time=time.time()
    if current_time-last_action_time>cooldown:
        if right_motion>sensitivity:
            pyautogui.press('volumeup')
            cv2.putText(frame1,"VOL UP ++",(w-250,100),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),3)
            last_action_time=current_time
        elif left_motion>sensitivity:
            pyautogui.press('volumedown')
            cv2.putText(frame1,"VOL DOWN --",(50,100),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)
            last_action_time=current_time
    cv2.rectangle(frame1,(0,0),(int(w*0.3),h),(0,0,255),2)
    cv2.putText(frame1,"WAVE HERE",(20,h-50),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)
    cv2.rectangle(frame1,(int(w*0.7),0),(w,h),(0,255,0),2)
    cv2.putText(frame1,"WAVE HERE",(w-200,h-50),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)
    cv2.imshow("Volume Control",frame1)
    frame1=frame2
    _,frame2=cap.read()
    if not _:break
    frame2=cv2.flip(frame2,1)
    if cv2.waitKey(1)==ord('q'):break
cap.release()
cv2.destroyAllWindows()
