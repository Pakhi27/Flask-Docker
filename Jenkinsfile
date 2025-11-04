pipeline {
    agent any

    environment {
        DOCKERHUB_CREDENTIALS = credentials('dockerhub')   // The ID you set in Jenkins
        IMAGE_NAME = "pakhisinghal27/flask-ci-cd"
    }

    stages {

        stage('Clone Code') {
            steps {
                echo "Cloning the repository..."
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                sh "docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} ."
            }
        }

        stage('Login to Docker Hub') {
            steps {
                echo "Logging in to Docker Hub..."
                sh "echo ${DOCKERHUB_CREDENTIALS_PSW} | docker login -u ${DOCKERHUB_CREDENTIALS_USR} --password-stdin"
            }
        }

        stage('Push Image to Docker Hub') {
            steps {
                echo "Pushing image to Docker Hub..."
                sh "docker push ${IMAGE_NAME}:${BUILD_NUMBER}"
            }
        }

        stage('Deploy Container') {
            steps {
                echo "Deploying container..."
                sh "docker stop flask_app || true"
                sh "docker rm flask_app || true"
                sh "docker run -d -p 5000:5000 --name flask_app ${IMAGE_NAME}:${BUILD_NUMBER}"
            }
        }
    }

    post {
        success {
            echo "✅ Deployment Successful! New Version: ${BUILD_NUMBER}"
        }
        failure {
            echo "❌ Deployment Failed!"
        }
    }
}
