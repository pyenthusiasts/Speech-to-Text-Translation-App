# Deployment Guide

This guide covers deploying the Speech-to-Text & Translation App to production.

## Table of Contents

- [Docker Deployment](#docker-deployment)
- [Cloud Platforms](#cloud-platforms)
- [Environment Configuration](#environment-configuration)
- [Security Considerations](#security-considerations)
- [Monitoring](#monitoring)

## Docker Deployment

### Single Container

```bash
# Build image
docker build -t speech-translation-app .

# Run container
docker run -d \
  -p 8000:8000 \
  -e WHISPER_MODEL_SIZE=base \
  -v $(pwd)/uploads:/app/uploads \
  --name speech-app \
  speech-translation-app
```

### Docker Compose (Recommended)

```bash
# Production deployment
docker-compose -f docker-compose.yml up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Cloud Platforms

### AWS Deployment

#### EC2 Deployment

1. Launch EC2 instance (t3.medium or larger recommended)
2. Install Docker and Docker Compose
3. Clone repository
4. Configure environment variables
5. Run with Docker Compose

```bash
# Install Docker
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Deploy app
git clone https://github.com/pyenthusiasts/Speech-to-Text-Translation-App.git
cd Speech-to-Text-Translation-App
docker-compose up -d
```

#### ECS Deployment

Use the provided `Dockerfile` to create a task definition and deploy to ECS.

### Google Cloud Platform

#### Cloud Run

```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/speech-translation-app

# Deploy to Cloud Run
gcloud run deploy speech-translation-app \
  --image gcr.io/PROJECT_ID/speech-translation-app \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi
```

### Heroku

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Set stack to container
heroku stack:set container

# Deploy
git push heroku main
```

### DigitalOcean

Deploy using App Platform or Droplets with Docker.

## Environment Configuration

### Production Environment Variables

Create a `.env` file:

```env
# Backend
API_HOST=0.0.0.0
API_PORT=8000
WHISPER_MODEL_SIZE=base
ENVIRONMENT=production

# Frontend
VITE_API_URL=https://your-domain.com

# CORS (configure appropriately)
ALLOWED_ORIGINS=https://your-domain.com

# Upload limits
MAX_UPLOAD_SIZE=100000000  # 100MB
```

### Secrets Management

For production, use proper secrets management:

- AWS: AWS Secrets Manager
- GCP: Secret Manager
- Azure: Key Vault
- Docker: Docker Secrets

## Security Considerations

### HTTPS/SSL

Always use HTTPS in production. Options:

1. **Let's Encrypt with Nginx**

```nginx
server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

2. **Cloud Platform SSL**

Most cloud platforms provide automatic SSL certificates.

### CORS Configuration

Update `backend/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-domain.com"],  # Specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### File Upload Security

- Validate file types and sizes
- Scan uploaded files for malware
- Use temporary storage with automatic cleanup
- Implement rate limiting

### API Security

- Use API keys or JWT tokens
- Implement rate limiting
- Add request size limits
- Enable CORS properly

## Monitoring

### Health Checks

The app includes a health check endpoint:

```bash
curl http://localhost:8000/
```

### Logging

Configure logging in production:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/app/logs/app.log'),
        logging.StreamHandler()
    ]
)
```

### Metrics

Consider adding:
- Prometheus for metrics
- Grafana for visualization
- ELK stack for log aggregation

### Error Tracking

Integrate error tracking:
- Sentry
- Rollbar
- Bugsnag

## Performance Optimization

### Caching

- Cache Whisper models in memory
- Use Redis for session storage
- Implement CDN for static assets

### Scaling

#### Horizontal Scaling

- Deploy multiple instances behind a load balancer
- Use container orchestration (Kubernetes, ECS)
- Implement queue system for async processing

#### Vertical Scaling

- Use GPU instances for faster Whisper inference
- Increase memory for larger models
- Use SSD storage

### Database

For persistent storage, add a database:
- PostgreSQL for user data
- MongoDB for document storage
- Redis for caching

## Backup and Recovery

### Data Backup

```bash
# Backup uploads
tar -czf uploads-backup-$(date +%Y%m%d).tar.gz uploads/

# Backup database (if applicable)
pg_dump dbname > backup-$(date +%Y%m%d).sql
```

### Disaster Recovery

- Regular backups (daily recommended)
- Store backups in different region/cloud
- Test recovery procedures
- Document recovery process

## Maintenance

### Updates

```bash
# Pull latest changes
git pull origin main

# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Check logs
docker-compose logs -f
```

### Model Updates

Update Whisper model:

```bash
# Update WHISPER_MODEL_SIZE in .env
# Restart service
docker-compose restart app
```

## Troubleshooting

### Common Issues

1. **Out of Memory**
   - Use smaller Whisper model
   - Increase container memory limits
   - Implement file size limits

2. **Slow Processing**
   - Use GPU instances
   - Implement queuing system
   - Add caching

3. **Upload Failures**
   - Check file size limits
   - Verify disk space
   - Check network timeouts

### Debug Mode

Enable debug logging:

```env
LOG_LEVEL=DEBUG
```

## Support

For deployment issues:
- Check GitHub Issues
- Review documentation
- Contact maintainers

---

**Last Updated**: 2024
