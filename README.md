# Yellow Color Detection using OpenCV

This project is a simple computer vision experiment built using Python and OpenCV. The objective is to detect yellow-colored objects in a live webcam feed and draw a bounding box around them. This code is purely for learning and understanding color-based object detection and is not intended for production-level accuracy.

The program starts by capturing video from the default webcam using OpenCV. Each frame from the video stream is processed independently inside a loop. The color to be detected (yellow) is defined in BGR format and converted internally to HSV color space because HSV makes color segmentation more reliable than BGR, especially under different lighting conditions.

A helper function (`get_bounds`) is used to generate lower and upper HSV limits for the given color. These limits define the acceptable range of yellow shades that should be detected. The current frame is converted from BGR to HSV, and a binary mask is created using `cv2.inRange`, where pixels falling inside the yellow range are marked white and everything else is black.

The binary mask is converted into a PIL image so that the `getbbox()` function can be used. This function returns the bounding box of the non-zero (white) region in the mask, which represents the detected yellow object. If a bounding box exists, a rectangle is drawn on the original video frame using OpenCV.

The processed video frame is displayed in real time. The program continues running until the user presses the `q` key. All windows are properly closed after exiting the loop.

This project helped me understand:
- Color detection using HSV color space
- Real-time video processing with OpenCV
- Mask creation using thresholding
- Bounding box extraction for detected objects
- Integration of OpenCV with PIL for image analysis
