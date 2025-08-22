
pipeline {
  agent any
  environment {
    IMAGE_NAME = "yourdockerhub/flask-cicd-demo"
    DOCKERHUB_USER = credentials('dockerhub-user')
    DOCKERHUB_PASS = credentials('dockerhub-pass')
    DEPLOY_MODE = "local"  // change to "ssh" for remote deploy
    DEPLOY_HOST = credentials('deploy_host')  // string credential
    DEPLOY_USER = credentials('deploy_user')  // string credential
  }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Build') {
      steps {
        sh 'docker build -t $IMAGE_NAME:$BUILD_NUMBER .'
      }
    }
    stage('Test') {
      steps {
        sh 'docker run --rm -d --name app -p 5000:5000 $IMAGE_NAME:$BUILD_NUMBER && sleep 3'
        sh 'curl -f http://localhost:5000/healthz'
      }
      post {
        always { sh 'docker rm -f app || true' }
      }
    }
    stage('Push Image') {
      steps {
        sh 'echo $DOCKERHUB_PASS | docker login -u $DOCKERHUB_USER --password-stdin'
        sh 'docker tag $IMAGE_NAME:$BUILD_NUMBER $IMAGE_NAME:latest'
        sh 'docker push $IMAGE_NAME:$BUILD_NUMBER'
        sh 'docker push $IMAGE_NAME:latest'
      }
    }
    stage('Deploy') {
      when { expression { return env.DEPLOY_MODE == "local" || env.DEPLOY_MODE == "ssh" } }
      steps {
        script {
          if (env.DEPLOY_MODE == "local") {
            sh 'docker rm -f flask-cicd || true'
            sh 'docker run -d --name flask-cicd -p 5000:5000 -e APP_VERSION=$BUILD_NUMBER $IMAGE_NAME:latest'
          } else {
            sh '''
            ssh -o StrictHostKeyChecking=no ${DEPLOY_USER}@${DEPLOY_HOST} '
              docker pull $IMAGE_NAME:latest &&
              docker rm -f flask-cicd || true &&
              docker run -d --name flask-cicd -p 5000:5000 -e APP_VERSION=$BUILD_NUMBER $IMAGE_NAME:latest
            '
            '''
          }
        }
      }
    }
  }
  post {
    always { sh 'docker logout || true' }
  }
}
