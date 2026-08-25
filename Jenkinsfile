pipeline {
    agent any
    
    stages{
        stage("Code") {
            steps{
                checkout scm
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
        stage("Post-deploy Validation") {
            steps{
                sh '''
                    set -e
                    docker-compose ps
                    docker-compose exec -T mysql mysqladmin ping -h localhost -uroot -p${MYSQL_ROOT_PASSWORD:-admin}
                    docker-compose exec -T backend sh -c 'wget -qO- http://localhost:5000/ >/dev/null'
                '''
            }
        }
    }
}

