pipeline {
    agent any

    environment {
        IMAGE_NAME = "securedev-app"
        CONTAINER_NAME = "securedev-prod"
    }

    stages {
        stage('1. Construccion') {
            steps {
                bat "docker build -t %IMAGE_NAME%:latest ."
            }
        }

        stage('2. Pruebas de Sintaxis') {
            steps {
                bat "docker run --rm %IMAGE_NAME%:latest python -m py_compile app.py"
            }
        }

        stage('3. Despliegue') {
            steps {
                bat "docker stop %CONTAINER_NAME% 2>nul || exit /b 0"
                bat "docker rm %CONTAINER_NAME% 2>nul || exit /b 0"
                bat "docker run -d --name %CONTAINER_NAME% -p 5000:5000 %IMAGE_NAME%:latest"
                bat "timeout /t 5 /nobreak > nul"
            }
        }

        stage('4. Seguridad OWASP ZAP') {
            steps {
                bat 'docker run --rm -v "%WORKSPACE%:/zap/wrk/:rw" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:5000 -r zap_report.html || exit /b 0'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'zap_report.html', allowEmptyArchive: true
        }
    }
}