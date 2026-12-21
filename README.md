> ⚠️ **Old version — no longer maintained.** The current version is **[Nexora-control-with-ai-bot](https://github.com/Gowthamkumar09/Nexora-control-with-ai-bot)**. This repo is kept for history only.

# Remote Laptop Control and Tracking System

A Python-based remote laptop management system built with Flask that enables secure control and monitoring of a laptop from a smartphone or any web browser. The application provides live screen viewing, remote power management, screenshot capture, system monitoring, and secure remote access through ngrok.

## Features

* Secure authentication system
* Live screen streaming
* Remote screenshot capture
* System status monitoring (CPU, RAM, Battery, Uptime)
* Remote shutdown and restart
* Sleep, hibernate, and lock controls
* User logout functionality
* Public remote access using ngrok
* Automatic email notification with access link

## Technologies Used

* Python
* Flask
* OpenCV
* MSS
* PyAutoGUI
* Psutil
* Ngrok
* SMTP Email Services

## Project Outcome

Developed a practical remote device management solution while gaining hands-on experience in web development, automation, networking, system administration, and Python programming. AI-assisted tools were used for development support, debugging, and learning purposes.


## Configuration

The app reads login and email settings from environment variables. See [weblinking/.env.example](weblinking/.env.example) for the variable names; put real values in your local environment and never commit them. Set `LAPTOP_CONTROL_USERNAME` and `LAPTOP_CONTROL_PASSWORD` before using the app. Email notifications are optional and need `EMAIL_SENDER`, `EMAIL_PASSWORD`, and `EMAIL_RECEIVER`.
