# Deployment

Local (Docker):
- docker-compose up --build

CI: GitHub Actions will build the image and run tests.
Production notes:
- Use a managed k8s cluster or ECS. Store telemetry in a persistent store.
- Add secrets via environment variables or secrets manager.
