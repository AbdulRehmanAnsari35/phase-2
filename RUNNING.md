# Todo Application - Startup Guide

This guide explains how to run the Todo application with both backend and frontend servers.

## Prerequisites

- Python 3.11+
- Node.js and npm
- The project dependencies already installed

## Running the Application

### Option 1: Run Both Servers Together (Recommended)

Double-click the `start_both.bat` file to start both the backend and frontend servers in separate command windows.

- Backend will run on http://localhost:8000
- Frontend will run on http://localhost:3000
- Backend API documentation available at http://localhost:8000/docs

### Option 2: Run Servers Separately

#### Backend Server
1. Open a command prompt
2. Navigate to the `backend` directory
3. Double-click the `start_backend.bat` file
4. The server will start on port 8000

#### Frontend Server
1. Open a command prompt
2. Navigate to the `frontend` directory
3. Double-click the `start_frontend.bat` file
4. The server will start on port 3000

## Troubleshooting

1. If you get a "command not found" error, make sure you have Python, Node.js, and npm installed and added to your PATH.

2. If the backend fails to connect to the database, check the `.env` file in the backend directory to ensure the database URL is correct.

3. If the frontend fails to start, make sure all dependencies are installed by running `npm install` in the frontend directory.

4. If you encounter any issues with the virtual environment, you can recreate it by running:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Stopping the Servers

To stop either server, close its respective command prompt window.

## Notes

- The backend server uses port 8000
- The frontend server uses port 3000
- The backend expects the frontend to be accessible at http://localhost:3000 for CORS purposes