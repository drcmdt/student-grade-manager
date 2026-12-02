pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        skipDefaultCheckout()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        IMAGE_NAME = 'student-grade-manager'
        CONTAINER_NAME = 'grade-manager'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker run --rm \
                      -v "$WORKSPACE:/app:ro" \
                      -w /app \
                      python:3.12-slim \
                      sh -c "pip install --no-cache-dir pytest && python -m pytest -v -p no:cacheprovider"
                '''
            }
        }

        stage('Build') {
            steps {
                sh '''
                    docker build \
                      -t $IMAGE_NAME:$BUILD_NUMBER .
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f $CONTAINER_NAME || true

                    docker run -d \
                      --name $CONTAINER_NAME \
                      -p 127.0.0.1:5000:5000 \
                      $IMAGE_NAME:$BUILD_NUMBER
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    curl --fail \
                      --retry 10 \
                      --retry-delay 2 \
                      --retry-all-errors \
                      --connect-timeout 5 \
                      --max-time 10 \
                      http://127.0.0.1:5000/
                '''
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully.'
        }

        failure {
            echo 'Pipeline failed. Check console output.'

            sh '''
                docker ps -a --filter name=$CONTAINER_NAME
                docker logs --tail 50 $CONTAINER_NAME || true
            '''
        }
    }
}