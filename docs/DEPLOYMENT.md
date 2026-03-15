# Deployment Guide

This guide covers different deployment options for the Smart Health Assistant application.

## Table of Contents

- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Cloud Deployment](#cloud-deployment)
- [Production Considerations](#production-considerations)

## Local Development

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-health-assistant.git
   cd smart-health-assistant
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Frontend Setup** (in a new terminal)
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## Docker Deployment

### Using Docker Compose (Recommended)

1. **Build and run all services**
   ```bash
   docker-compose up --build
   ```

2. **Run in background**
   ```bash
   docker-compose up -d
   ```

3. **Stop services**
   ```bash
   docker-compose down
   ```

### Individual Docker Containers

#### Backend Only
```bash
cd backend
docker build -t health-assistant-backend .
docker run -p 8000:8000 health-assistant-backend
```

#### Frontend Only
```bash
cd frontend
docker build -t health-assistant-frontend .
docker run -p 5173:5173 health-assistant-frontend
```

## Cloud Deployment

### AWS Deployment

#### Using AWS ECS with Fargate

1. **Create ECR repositories**
   ```bash
   aws ecr create-repository --repository-name health-assistant-backend
   aws ecr create-repository --repository-name health-assistant-frontend
   ```

2. **Build and push images**
   ```bash
   # Get login token
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

   # Build and push backend
   cd backend
   docker build -t health-assistant-backend .
   docker tag health-assistant-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/health-assistant-backend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/health-assistant-backend:latest

   # Build and push frontend
   cd ../frontend
   docker build -t health-assistant-frontend .
   docker tag health-assistant-frontend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/health-assistant-frontend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/health-assistant-frontend:latest
   ```

3. **Create ECS task definition and service**
   - Use the AWS Console or CLI to create ECS resources
   - Configure load balancer for public access
   - Set up auto-scaling policies

#### Using AWS Lambda (Backend Only)

1. **Install Mangum for ASGI support**
   ```bash
   pip install mangum
   ```

2. **Create Lambda handler**
   ```python
   # lambda_handler.py
   from mangum import Mangum
   from main import app

   handler = Mangum(app)
   ```

3. **Deploy using AWS SAM or Serverless Framework**

### Google Cloud Platform

#### Using Cloud Run

1. **Build and push to Container Registry**
   ```bash
   # Configure Docker for GCP
   gcloud auth configure-docker

   # Build and push backend
   cd backend
   docker build -t gcr.io/PROJECT_ID/health-assistant-backend .
   docker push gcr.io/PROJECT_ID/health-assistant-backend

   # Deploy to Cloud Run
   gcloud run deploy health-assistant-backend \
     --image gcr.io/PROJECT_ID/health-assistant-backend \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

### Heroku Deployment

#### Backend (FastAPI)

1. **Create Procfile**
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. **Deploy**
   ```bash
   cd backend
   heroku create your-app-name-backend
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

#### Frontend (Static Site)

1. **Build for production**
   ```bash
   cd frontend
   npm run build
   ```

2. **Deploy to Netlify, Vercel, or similar**

## Production Considerations

### Security

1. **Environment Variables**
   ```bash
   # Backend .env
   DATABASE_URL=postgresql://user:pass@host:port/db
   SECRET_KEY=your-secret-key
   CORS_ORIGINS=https://yourdomain.com
   ```

2. **HTTPS Configuration**
   - Use reverse proxy (nginx) with SSL certificates
   - Configure CORS for production domains
   - Implement rate limiting

3. **API Security**
   ```python
   # Add to main.py
   from fastapi.middleware.trustedhost import TrustedHostMiddleware
   
   app.add_middleware(
       TrustedHostMiddleware, 
       allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
   )
   ```

### Performance

1. **Database Optimization**
   - Use PostgreSQL for production
   - Implement connection pooling
   - Add database indexes

2. **Caching**
   ```python
   # Add Redis caching
   from fastapi_cache import FastAPICache
   from fastapi_cache.backends.redis import RedisBackend
   
   @app.on_event("startup")
   async def startup():
       redis = aioredis.from_url("redis://localhost")
       FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
   ```

3. **Load Balancing**
   - Use multiple backend instances
   - Implement health checks
   - Configure auto-scaling

### Monitoring

1. **Logging**
   ```python
   import logging
   
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   ```

2. **Health Checks**
   ```python
   @app.get("/health")
   async def health_check():
       return {"status": "healthy", "timestamp": datetime.utcnow()}
   ```

3. **Metrics**
   - Use Prometheus for metrics collection
   - Set up Grafana dashboards
   - Monitor API response times and error rates

### Backup and Recovery

1. **Model Backup**
   - Store models in cloud storage (S3, GCS)
   - Version control for model files
   - Automated backup schedules

2. **Database Backup**
   - Regular database backups
   - Point-in-time recovery
   - Cross-region replication

### CI/CD Pipeline

1. **GitHub Actions Example**
   ```yaml
   # .github/workflows/deploy.yml
   name: Deploy to Production
   
   on:
     push:
       branches: [main]
   
   jobs:
     deploy:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v2
         - name: Deploy to production
           run: |
             # Your deployment commands
   ```

2. **Testing in Pipeline**
   - Run unit tests
   - Integration tests
   - Security scans
   - Performance tests

## Environment-Specific Configurations

### Development
```python
# config/development.py
DEBUG = True
CORS_ORIGINS = ["http://localhost:5173"]
DATABASE_URL = "sqlite:///./test.db"
```

### Production
```python
# config/production.py
DEBUG = False
CORS_ORIGINS = ["https://yourdomain.com"]
DATABASE_URL = os.getenv("DATABASE_URL")
```

## Troubleshooting

### Common Issues

1. **CORS Errors**
   - Check CORS_ORIGINS configuration
   - Verify frontend URL matches allowed origins

2. **Model Loading Errors**
   - Ensure all model files are present
   - Check file permissions
   - Verify scikit-learn version compatibility

3. **Memory Issues**
   - Monitor memory usage
   - Implement model lazy loading
   - Use smaller model variants if needed

### Performance Optimization

1. **Model Optimization**
   - Use model quantization
   - Implement model caching
   - Consider model serving frameworks (TensorFlow Serving, TorchServe)

2. **API Optimization**
   - Implement request batching
   - Use async/await for I/O operations
   - Add response compression