
pipeline {
    agent any

    environment {
        PYTHON = 'C:/Users/infyz/AppData/Local/Programs/Python/Python310/python.exe'
    }

    stages {

        stage('Verify Python') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Install Playwright') {
            steps {
                bat '"%PYTHON%" -m playwright install chromium'
            }
        }

        stage('Run Pytest') {
            steps {
                bat 'if not exist reports mkdir reports'

                bat '"%PYTHON%" -m pytest -v -s tests/ --html=reports/report.html --self-contained-html --junitxml=reports/results.xml'
            }
        }
    }

    post {
        always {
            script {
                if (fileExists('reports/results.xml')) {
                    junit testResults: 'reports/results.xml'
                }

                if (fileExists('reports/report.html')) {
                    publishHTML(target: [
                        reportDir: 'reports',
                        reportFiles: 'report.html',
                        reportName: 'Playwright HTML Report',
                        keepAll: true,
                        alwaysLinkToLastBuild: true
                    ])
                }
            }

            archiveArtifacts artifacts: 'reports/**',
                             allowEmptyArchive: true
        }
    }
}
