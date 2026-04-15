pipeline {
    agent any

    environment {
        BACKEND_IMAGE = "predictx-backend:latest"
        FRONTEND_IMAGE = "predictx-frontend:latest"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('BuildBackend') {
            steps {
                dir('backend') {
                    echo 'Building Backend...'
                }
            }
        }

        stage('BuildFrontend') {
            steps {
                dir('industrial-iot') {
                    echo 'Building Frontend...'
                }
            }
        }

        stage('Dockerize') {
            steps {
                sh "docker compose build"
            }
        }
    }
}
