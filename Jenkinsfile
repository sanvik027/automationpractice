pipeline {
    agent any

    environment {
        // Change this to the full python.exe path if Python is not on Jenkins' PATH.
        PYTHON = 'python'
    }

    stages {
        stage('Verify Python') {
            steps {
                bat '''
                    "%PYTHON%" --version
                    if errorlevel 1 (
                        echo ERROR: Python could not be started.
                        echo Install Python for the Jenkins service account, add it to that account's PATH,
                        echo or set PYTHON to the full python.exe path.
                        exit /b 1
                    )
                '''
            }
        }

        stage('Create virtual environment') {
            steps {
                bat '"%PYTHON%" -m venv .venv'
            }
        }

        stage('Install dependencies') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pip install --upgrade pip'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Install Playwright browser') {
            steps {
                bat '.venv\\Scripts\\python.exe -m playwright install chromium'
            }
        }

        stage('Run tests') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'automationexercise-test-account',
                    usernameVariable: 'APP_EMAIL',
                    passwordVariable: 'APP_PASSWORD'
                )]) {
                    bat '.venv\\Scripts\\python.exe -m pytest --headless'
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts(
                artifacts: 'reports/report.html,screenshots/**,logs/automation.log',
                allowEmptyArchive: true
            )
        }
    }
}
