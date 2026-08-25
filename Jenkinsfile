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
        stage("Verify") {
            steps{
                sh "docker run -d --rm --name flaskapp_verify flaskapp"
                sh "sleep 10"
                sh "docker logs flaskapp_verify"
                sh "docker rm -f flaskapp_verify"
            }
        }
        stage("Push to Repository") {
            steps{
                withCredentials([usernamePassword(credentialsId:"dockerhub", passwordVariable:"dockerhubPass", usernameVariable:"dockerhubUser")]) {
                    sh 'echo "$dockerhubPass" | docker login -u "$dockerhubUser" --password-stdin'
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
    }
}

