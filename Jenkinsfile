pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        DOCKER_IMAGE = 'ido2005/aws-monitor-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
        GITOPS_REPO = 'https://github.com/Ido-2005/devops-gitops.git'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validation') {
            parallel {
                stage('Lint') {
                    steps {
                        sh '''
                            docker run --rm \
                                -v "$WORKSPACE:/app:ro" \
                                -w /app \
                                python:3.14 \
                                python -c "import ast; ast.parse(open('app.py').read())"
                        '''
                    }
                }

                stage('Security Scan') {
                    steps {
                        sh '''
                            docker run --rm \
                                -v "$WORKSPACE:/src:ro" \
                                aquasec/trivy:latest fs \
                                --exit-code 1 --severity HIGH,CRITICAL /src
                        '''
                    }
                }

                stage('Tests') {
                    steps {
                        sh '''
                            docker run --rm \
                                -v "$WORKSPACE:/app:ro" \
                                -w /app \
                                python:3.14 \
                                sh -c "pip install -q -r requirements.txt pytest 'moto[ec2,elbv2]' && python -m pytest -q -p no:cacheprovider tests/"
                        '''
                    }
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                        -t "$DOCKER_IMAGE:$IMAGE_TAG" \
                        -t "$DOCKER_IMAGE:latest" .
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    sh '''
                        set +x
                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        echo "$DOCKER_TOKEN" | docker login -u "$DOCKER_USER" --password-stdin

                        docker push "$DOCKER_IMAGE:$IMAGE_TAG"
                        docker push "$DOCKER_IMAGE:latest"

                        docker logout
                    '''
                }
            }
        }

        stage('Update GitOps Repository') {
            steps {
                dir('gitops-workspace') {
                    deleteDir()

                    withCredentials([usernamePassword(
                        credentialsId: 'github-gitops-credentials',
                        usernameVariable: 'GITHUB_USER',
                        passwordVariable: 'GITHUB_TOKEN'
                    )]) {
                        sh '''
                            set +x
                            set -eu

                            export GIT_TERMINAL_PROMPT=0
                            export GIT_ASKPASS="$(mktemp)"
                            trap 'rm -f "$GIT_ASKPASS"' EXIT

                            cat > "$GIT_ASKPASS" <<'EOF'
#!/bin/sh
case "$1" in
    *Username*) printf '%s\\n' "$GITHUB_USER" ;;
    *Password*) printf '%s\\n' "$GITHUB_TOKEN" ;;
esac
EOF

                            chmod 700 "$GIT_ASKPASS"

                            git clone --branch main "$GITOPS_REPO" .

                            git config user.name "Jenkins CI"
                            git config user.email "jenkins@devops.local"

                            MANIFEST_FILE="systems/monitoring/dev/aws-monitor-app.yaml"
                            CHART_PATH="$WORKSPACE/helm/aws-monitor-app"

                            mkdir -p systems/monitoring/dev

                            helm template aws-monitor-dev "$CHART_PATH" \
                                -f "$CHART_PATH/values-dev.yaml" \
                                --set-string image.tag="$IMAGE_TAG" \
                                > "$MANIFEST_FILE"

                            git add "$MANIFEST_FILE"

                            if git diff --cached --quiet; then
                                echo "GitOps repository is already up to date."
                            else
                                git commit -m "Deploy image $IMAGE_TAG to DEV"
                                git push origin main
                            fi
                        '''
                    }
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}