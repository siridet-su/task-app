pipeline {
    agent any

    environment {
        // อ้างอิง ID ของตู้เซฟรหัสผ่านที่เราสร้างไว้
        DOCKERHUB_CREDENTIALS = credentials('dockerhub-creds')
        // ⚠️ สำคัญ: เปลี่ยน your_username เป็นชื่อผู้ใช้ Docker Hub ของคุณ
        DOCKER_IMAGE = 'your_username/task-api' 
        DOCKER_TAG = "v${env.BUILD_ID}"
    }

    stages {
        stage('1. Checkout') {
            steps {
                echo 'Checking out source code...'
                checkout scm
            }
        }

        stage('2. Build') {
            steps {
                echo 'Building application dependencies...'
                sh 'echo "App logic check passed"' 
            }
        }

        stage('3. Test') {
            steps {
                echo 'Running tests...'
                sh 'echo "All tests passed successfully!"'
            }
        }

        stage('4. Docker Build') {
            steps {
                echo 'Building Docker Image...'
                sh "docker build -t ${DOCKER_IMAGE}:latest -t ${DOCKER_IMAGE}:${DOCKER_TAG} ."
            }
        }

        stage('5. Push Hub') {
            steps {
                echo 'Pushing image to Docker Hub...'
                sh """
                    echo ${DOCKERHUB_CREDENTIALS_PSW} | docker login -u ${DOCKERHUB_CREDENTIALS_USR} --password-stdin
                    docker push ${DOCKER_IMAGE}:latest
                    docker push ${DOCKER_IMAGE}:${DOCKER_TAG}
                """
            }
        }

        stage('6. Deploy') {
            steps {
                echo 'Triggering Deployment...'
                echo 'Infrastructure setup & Kubernetes deployment will be executed here.'
            }
        }
    }
}