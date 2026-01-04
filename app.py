from flask import Flask, render_template, Response
import cv2
import os

app = Flask(__name__)
camera = cv2.VideoCapture(0)

# Load cascades once from OpenCV's data directory
face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
eye_cascade_path = cv2.data.haarcascades + 'haarcascade_eye.xml'
detector = cv2.CascadeClassifier(face_cascade_path)
eyes_cascade = cv2.CascadeClassifier(eye_cascade_path)

if detector.empty():
    raise FileNotFoundError(f"Face cascade not found at {face_cascade_path}.\n" \
                            "Install opencv-data or place the XML there.")
if eyes_cascade.empty():
    raise FileNotFoundError(f"Eye cascade not found at {eye_cascade_path}.")


def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break

        try:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
                roi_gray = gray[y:y + h, x:x + w]
                roi_color = frame[y:y + h, x:x + w]
                eyes = eyes_cascade.detectMultiScale(roi_gray)
                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)

        except Exception as exc:
            # If detection fails, log and stop streaming gracefully
            print('Face detection error:', exc)
            break

        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video')
def video():
    return Response(generate_frames(),mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    app.run(debug=True) 
