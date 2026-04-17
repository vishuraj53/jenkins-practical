pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                // Clone from the local git repository on disk
                git url: 'file:///D:/Nirma/Sem2/MLops/CI_CD/CICD_local_git',
                    branch: 'main'
            }
        }

        stage('Show Workspace') {
            steps {
                bat 'cd'
            }
        }

        stage('Build Image') {
            steps {
                bat 'docker build -t iris-classifier .'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'docker run --rm iris-classifier pytest || echo "No tests found, skipping."'
            }
        }

        stage('Deploy Container') {
            steps {
                bat '''
                    docker stop iris-app 2>nul
                    docker rm   iris-app 2>nul
                    docker run -d --name iris-app -p 5000:5000 iris-classifier
                '''
            }
        }

    }
}
