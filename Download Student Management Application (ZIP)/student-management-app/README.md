# Student Management Application

A beginner-friendly Flask web application for adding, viewing, and deleting students.

## Build on your Ubuntu VM
```bash
cd ~/Downloads/student-management-app
docker build -t student-management:v1 .
docker run -d --name student-app -p 5000:5000 student-management:v1
```
Open http://localhost:5000 in the Ubuntu VM browser.

## Push to Docker Hub
```bash
docker login
docker tag student-management:v1 YOUR_DOCKERHUB_USERNAME/student-management:v1
docker push YOUR_DOCKERHUB_USERNAME/student-management:v1
```
Replace `YOUR_DOCKERHUB_USERNAME` with your actual Docker Hub username.

## Notes
Student data is stored in memory only and will be lost when the container restarts. This project is for learning, not production deployment.
