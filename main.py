import cv2
import numpy as np 
import re

def apply_color_filter(image, filter_type):
    """Apply the specified color filter to the image"""
    #Create a copy of the image to avoid modifying the original
    filtered_image = image.copy()
    if filter_type == "red_tint":
        filtered_image [:,:,1] = 0
        filtered_image [:,:,0] = 0
    elif filter_type == "blue_tint":
        filtered_image[:,:,1] = 0
        filtered_image[:,:,2] = 0
    elif filter_type =="green_tint":
        filtered_image[:,:,0] = 0
        filtered_image[:,:,2] = 0
    elif filter_type =="increase_red":
        filtered_image[:,:,2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filter_type =="decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    elif filter_type == "increase_green":                                          # NEW
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], 50)            # NEW
    elif filter_type == "decrease_red":                                            # NEW
        filtered_image[:, :, 2] = cv2.subtract(filtered_image[:, :, 2], 50)       # NEW
    return filtered_image

image_path = 'example.jpg' 
image = cv2.imread(image_path)
if image is None:
    print("Error: Image not found!")
else:
    filter_type = "original"
    print("Press the following keys to apply filters:")
    print("r - Red Tint")
    print("b - Blue Tint")
    print("g - Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("UP ARROW - Increase Green Intensity")       # NEW
    print("DOWN ARROW - Decrease Red Intensity")       # NEW
    print("q - Quit")
    while True:
        filtered_image = apply_color_filter(image, filter_type)
        cv2.imshow("Filtered Image", filtered_image)
        key = cv2.waitKey(0) & 0xFF
        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('g'):
            filter_type = "green_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord('d'):
            filter_type = "decrease_blue"
        elif key == ord('i'):
            filter_type = "increase_red"
        elif key == 82:                                # NEW - up arrow key code
            filter_type = "increase_green"            # NEW
        elif key == 84:                               # NEW - down arrow key code
            filter_type = "decrease_red"              # NEW
        elif key == ord('q'):
            filename = input("Enter filename to save: ")                           # NEW
            filename = re.sub(r'[^\w]', '_', filename)                             # NEW - handle invalid characters
            cv2.imwrite(f"images/{filename}.jpg", filtered_image)                  # NEW
            print(f"Image saved as images/{filename}.jpg")                         # NEW
            print ("Exiting...")
            break
        else:
            print ("Invalid key! Please use 'r', 'b', 'g', 'i', 'd', or 'q'.")
        cv2.destroyAllWindows()