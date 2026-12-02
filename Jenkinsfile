pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/your-repo-url.git'
            }
        }

        stage('Test') {
            steps {
                script {
                    def container = docker.image('python:3.12-slim').withRun('-v ${WORKSPACE}:/app') {
                        sh 'pytest'
                    }
                    container.stop()
                }
            }
        }

        stage('Build') {
            steps {
                script {
                    docker.build('student-grade-manager:${BUILD_NUMBER}')
                }
            }
        }

        stage('Deploy') {
            steps {
                script {
                    docker.image('student-grade-manager:${BUILD_NUMBER}').withRun('-p 127.0.0.1:5000:5000') {
                        sh 'echo "Application deployed"'
                    }
                }
            }
        }

        stage('Verify') {
            steps {
                script {
                    def retries = 5
                    def success = false
                    for (int i = 0; i < retries; i++) {
                        def result = sh(script: 'curl -s http://127.0.0.1:5000', returnStdout: true)
                        if (result.contains('Hello, World!')) {
                            success = true
                            break
                        }
                        sleep 10
                    }
                    if (!success) {
                        error 'Application verification failed'
                    }
                }
            }
        }
    }
}
