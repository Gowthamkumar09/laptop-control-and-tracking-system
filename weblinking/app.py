from flask import Flask, render_template, Response, send_file, jsonify
import pyautogui
import psutil
import platform
import datetime
import os
import subprocess
import uuid
import cv2
import numpy as np
import mss

# ================= APP =================

app = Flask(__name__)

SCREENSHOT_FOLDER = "screenshots"
os.makedirs(SCREENSHOT_FOLDER, exist_ok=True)


# ================= LIVE SCREEN =================

def generate_screen():
    with mss.mss() as screen_capture:

        if len(screen_capture.monitors) < 2:
            return

        monitor = screen_capture.monitors[1]

        while True:
            image = np.array(screen_capture.grab(monitor))
            frame = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)

            success, buffer = cv2.imencode(
                ".jpg",
                frame,
                [cv2.IMWRITE_JPEG_QUALITY, 75]
            )

            if not success:
                continue

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )


# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")


# ================= LIVE VIEW =================

@app.route("/live")
def live():
    return Response(
        generate_screen(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# ================= SCREENSHOT =================

@app.route("/screenshot", methods=["POST"])
def screenshot():

    filename = (
        "shot_"
        + datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        + ".png"
    )

    path = os.path.join(SCREENSHOT_FOLDER, filename)

    pyautogui.screenshot(path)

    return jsonify({
        "success": True,
        "message": "Screenshot saved",
        "filename": filename
    })


@app.route("/view_screenshot")
def view_screenshot():

    files = [
        f for f in os.listdir(SCREENSHOT_FOLDER)
        if f.lower().endswith(".png")
    ]

    if not files:
        return "No screenshots available", 404

    latest = max(
        files,
        key=lambda f: os.path.getmtime(
            os.path.join(SCREENSHOT_FOLDER, f)
        )
    )

    return send_file(
        os.path.join(SCREENSHOT_FOLDER, latest)
    )


# ================= SYSTEM STATUS =================

@app.route("/status")
def status():

    battery = psutil.sensors_battery()

    uptime = (
        datetime.datetime.now()
        - datetime.datetime.fromtimestamp(psutil.boot_time())
    )

    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent,
        "battery": battery.percent if battery else None,
        "uptime": str(uptime).split(".")[0],
        "platform": platform.system()
    })


# ================= POWER FUNCTIONS =================

def run_windows_command(command):

    if platform.system() != "Windows":
        return jsonify({
            "success": False,
            "message": "This operation is supported only on Windows."
        }), 400

    try:
        subprocess.Popen(
            command,
            shell=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return jsonify({
            "success": True,
            "message": "Command started successfully"
        })

    except OSError as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 500


@app.route("/shutdown", methods=["POST"])
def shutdown():
    return run_windows_command([
        "shutdown", "/s", "/t", "5"
    ])


@app.route("/restart", methods=["POST"])
def restart():
    return run_windows_command([
        "shutdown", "/r", "/t", "5"
    ])


@app.route("/sleep", methods=["POST"])
def sleep():
    return run_windows_command([
        "rundll32.exe",
        "powrprof.dll,SetSuspendState",
        "0", "1", "0"
    ])


@app.route("/hibernate", methods=["POST"])
def hibernate():
    return run_windows_command([
        "shutdown", "/h"
    ])


@app.route("/lock", methods=["POST"])
def lock():
    return run_windows_command([
        "rundll32.exe",
        "user32.dll,LockWorkStation"
    ])


@app.route("/logout_user", methods=["POST"])
def logout_user():
    return run_windows_command([
        "shutdown", "/l"
    ])


# ================= MAIN =================

if __name__ == "__main__":

    print("\n================================")
    print(" LAPTOP CONTROL SERVER")
    print("================================")
    print("Local URL: http://127.0.0.1:5000")
    print("Press CTRL+C to stop")
    print("================================\n")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        threaded=True
    )
