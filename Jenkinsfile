pipeline {
    agent any
    
    stages{
        stage("Code") {
            steps{
                git url: "https://github.com/thisisyatingarg/Docker-two-tier-app.git", branch:"master"
            }
        }
        stage("Build or Test") {
            steps{
                sh "docker build . -t flaskapp"
            }
        }
        stage("Push to Repository") {
            steps{
                withCredentials([usernamePassword(credentialsId:"dockerhub", passwordVariable:"dockerhubPass", usernameVariable:"dockerhubUser")]) {
                    sh "docker login -u ${env.dockerhubUser} -p ${env.dockerhubPass}"
                    sh "docker tag flaskapp ${env.dockerhubUser}/flaskapp:latest"
                    sh "docker push ${env.dockerhubUser}/flaskapp:latest"
                }
            }
        }
        stage("Deploy") {
            steps{
                sh "docker-compose down && docker-compose up -d"
            }
        }
        stage("Verify Deployment") {
            steps{
                sh '''
                    set -e
                    until docker-compose exec -T mysql mysqladmin ping -h mysql -u ${MYSQL_USER:-admin} -p${MYSQL_PASSWORD:-<supplied-at-deployment>} --silent; do
                      echo "Waiting for MySQL to become ready..."
                      sleep 2
                    done
                    until docker-compose exec -T backend python - <<'PY'
import urllib.request
urllib.request.urlopen('http://localhost:5000', timeout=5)
print('backend reachable')
PY
                    do
                      echo "Waiting for backend to become ready..."
                      sleep 2
                    done
                '''
            }
        }
    }
}

