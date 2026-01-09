"""
Docstring for Cam_Controlled_Servo_Hand

-- Publisher Details
@ Author : Muhammad Saad Khan
@ Original Provider : Core Electronics

@ Date of Editing : 30 / 12 / 2025

--- Operation Details
@ Version : Python 3.11.2
@ Operating System : Raspberry Pi Bookworm OS 
@ Computer : Raspberry Pi 5

--- Description
This is modified code originally provided by Core Electronics
It is designed to track the finger tip positions and checks which fingers are up and down
A model robotic hand, controlled by 5 180 degree servo motors, is then controlled using hand tracking system, with each finger controlling a respective servo
The servos are powered by the 5V power supply provided on the Raspberry Pi 5, since the specificed multi motor hand is not used, the thumb motor was disconnected to prevent power issue
The model hand is based of Hack Se Engineer's design 
"""

#Import the necessary Packages and scritps for this software to run 
from gpiozero import AngularServo
from picamera2 import Picamera2, Preview
import cv2
from collections import Counter
from module import findnameoflandmark,findpostion
import math

# --- Camera

# Since we are using the Wayland Bookworm OS, we need to intialise the camera
picam2 = Picamera2()
camera_video_config = picam2.create_video_configuration(main={"size": (640, 480)})
picam2.configure(camera_video_config)
picam2.start() # This will start the camera

# --- Mediapipe Landmarks

tip=[4,8,12,16,20]
tipname=[4,8,12,16,20]
fingers=[]
finger=[]

# --- Servo

indfig = AngularServo(17, min_pulse_width= 0.0006, max_pulse_width= 0.0023) # 0, BLUE
midfig = AngularServo(18, min_pulse_width= 0.0006, max_pulse_width= 0.0023) # 1, PURPLE
ringfig = AngularServo(27, min_pulse_width= 0.0006, max_pulse_width= 0.0023) # 2, GREEN
pinkfig = AngularServo(22, min_pulse_width= 0.0006, max_pulse_width= 0.0023) # 3, YELLOW
thumbfig = AngularServo(23, min_pulse_width= 0.0006, max_pulse_width= 0.0023) # 4, RED

# Intialising all servos to 0
indfig.angle = 0
midfig.angle = 0
ringfig.angle = 0
pinkfig.angle = 0
thumbfig.angle = 0

#Create an infinite loop which will produce the live feed to our desktop and that will search for hands
while True:
   # This is frame config for the Bookworm OS
   frame1 = picam2.capture_array()
   frame1 = cv2.cvtColor(frame1, cv2.COLOR_RGB2BGR) # Different colour sorting
           
   #produces the hand framework overlay ontop of the hand, you can choose the colour here too
   #results = hands.process(cv2.cvtColor(frame1, cv2.COLOR_BGR2RGB))   
   
   #Below is used to determine location of the joints of the fingers 
   a=findpostion(frame1)
   b=findnameoflandmark(frame1)
   fingers = [0,0,0,0,0]
     
   #Below is a series of If statement that will determine if a finger is up or down and
   #then will print the details to the console
   if len(a)!=0 and len(b)!=0:
      finger=[]
      if a[0][1:] < a[4][1:]: 
         finger.append(1)
         print (b[4])
          
      else:
         finger.append(0)   
        
      #fingers=[] 

      for id in range(5):
         if a[tip[id]][2] < a[tip[id]-2][2]:
            fingers.append(1)
         else:
            fingers.append(0)
   #Below will print to the terminal the number of fingers that are up or down          
   # fingers list will be our implementation for the servo fingers
   x = fingers
   for y in x:
      print("Current element: ", y)
      
   print("END")
   print("Length of the list:", len(x))
   
   if len(x) >= 8:
      if x[5] == 1: # Thumb
         thumbfig.angle = 0
         print("Thumb Up")
      else:
         thumbfig.angle = 90
         print("Thumb Down")
      if x[6] == 1: # Index
         indfig.angle = 0
         print("Index Up")
      else:
         indfig.angle = 90
         print("Index Down")
   
      if x[7] == 1: # Middle
         midfig.angle = 0
         print("Middle Up")
      else:
         midfig.angle = 90
         print("Middle Down")

      if x[8] == 1: # Ring
         ringfig.angle = 0
         print("Ring Up")
      else:
         ringfig.angle = -90
         print("Ring Down")

      if x[9] == 1: # Pinky
         pinkfig.angle = 0
         print("Pinky Up")
      else:
         pinkfig.angle = 90
         print("Pinky Down")
   else:
      indfig.angle = 0
      midfig.angle = 0
      ringfig.angle = 0
      pinkfig.angle = 0


      # Thumb won't be considered since I don't have the build hand for over 4 servo control 
   
     
   #Below shows the current frame to the desktop 
   cv2.imshow("Frame", frame1)
   key = cv2.waitKey(1) & 0xFF
     
   #Below states that if the |s| is press on the keyboard it will stop the system
   if key == ord("s"):
      indfig.angle = 0
      midfig.angle = 0
      ringfig.angle = 0
      pinkfig.angle = 0
      break

picam2.stop()
cv2.destroyAllWindows()
