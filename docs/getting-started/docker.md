# Docker Installation and Usage

## Overview

TPT Millennium provides Docker support for easy deployment and development. Docker containers allow you to run the application in isolated environments without worrying about system dependencies.

## Quick Start

### Using Docker Compose (Recommended)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/tpt-millennium/tpt-millennium.git
   cd tpt-millennium
   ```

2. **Run with Docker Compose**:
   ```bash
   docker-compose up -d
   ```

3. **Check logs**:
   ```bash
   docker-compose logs -f tpt-millennium
   ```

### Using Docker Directly

1. **Build the image**:
   ```bash
   docker build -t tpt-millennium .
   ```

2. **Run the container**:
   ```bash
   docker run -it --rm \
     -v $(pwd)/exports:/app/exports \
     -v $(pwd)/logs:/app/logs \
     tpt-millennium
   ```

## Docker Configuration

### Dockerfile Features

- **Multi-stage build**: Optimized for size and security
- **Non-root user**: Runs as unprivileged user for security
- **Health checks**: Automatic container health monitoring
- **Volume mounts**: Persistent storage for exports and logs
- **Qt GUI support**: Configured for GUI applications

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `QT_QPA_PLATFORM` | Qt platform plugin | `offscreen` |
| `DISPLAY` | X11 display | `:99` |
| `XDG_RUNTIME_DIR` | XDG runtime directory | `/tmp/runtime-tpt` |

### Volumes

| Host Path | Container Path | Purpose |
|-----------|----------------|---------|
| `./exports` | `/app/exports` | Export files |
| `./logs` | `/app/logs` | Log files |
| `./test_reports` | `/app/test_reports` | Test reports |

## Usage Examples

### Running Tests in Docker

```bash
# Run all tests
docker-compose exec tpt-millennium python run_tests.py

# Run specific test
docker-compose exec tpt-millennium python -m pytest tests/test_mathematical.py -v
```

### Accessing Container Shell

```bash
# Get a shell in the running container
docker-compose exec tpt-millennium bash

# Or with Docker directly
docker run -it --rm tpt-millennium bash
```

### Exporting Results

Results are automatically saved to the mounted volumes:

```bash
# View exported results
ls -la exports/

# Copy results to host
docker cp $(docker-compose ps -q tpt-millennium):/app/exports ./exports
```

## GUI Support

### Linux with X11

To run the GUI version on Linux:

1. **Allow Docker to connect to X server**:
   ```bash
   xhost +local:docker
   ```

2. **Run with GUI support**:
   ```bash
   docker run -it --rm \
     -e DISPLAY=$DISPLAY \
     -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
     -v $HOME/.Xauthority:/root/.Xauthority:rw \
     --net=host \
     tpt-millennium
   ```

### macOS

For macOS GUI support, you may need XQuartz:

```bash
# Install XQuartz
brew install xquartz

# Allow connections
xhost + 127.0.0.1

# Run container
docker run -it --rm \
  -e DISPLAY=host.docker.internal:0 \
  tpt-millennium
```

### Windows

For Windows GUI support, you may need VcXsrv or similar X server.

## Development with Docker

### Development Workflow

1. **Mount source code**:
   ```bash
   docker run -it --rm \
     -v $(pwd):/app \
     -v $(pwd)/exports:/app/exports \
     tpt-millennium bash
   ```

2. **Install development dependencies**:
   ```bash
   pip install pytest black flake8 mypy
   ```

3. **Run development commands**:
   ```bash
   python run_tests.py
   black .
   flake8 .
   ```

### Hot Reload

For development with hot reload:

```yaml
# docker-compose.dev.yml
version: '3.8'
services:
  tpt-millennium:
    build: .
    volumes:
      - .:/app
      - ./exports:/app/exports
    environment:
      - PYTHONPATH=/app
    command: python main.py
```

## Troubleshooting

### Common Issues

#### Container won't start
```bash
# Check logs
docker-compose logs tpt-millennium

# Check container status
docker-compose ps

# Rebuild and restart
docker-compose down
docker-compose up --build
```

#### GUI not displaying
```bash
# Check X11 permissions
xhost +

# Verify DISPLAY variable
echo $DISPLAY

# Try with different Qt platform
docker run -e QT_QPA_PLATFORM=xcb tpt-millennium
```

#### Permission issues
```bash
# Fix volume permissions
sudo chown -R $USER:$USER exports/ logs/

# Or run container as current user
docker run --user $(id -u):$(id -g) tpt-millennium
```

#### Memory issues
```bash
# Increase Docker memory limit
# Docker Desktop: Settings > Resources > Memory

# Or limit container memory
docker run --memory=4g --memory-swap=4g tpt-millennium
```

### Performance Optimization

#### Build optimizations
```dockerfile
# Use multi-stage builds
FROM python:3.11-slim as builder
# Build dependencies here

FROM python:3.11-slim as runtime
# Copy only runtime dependencies
```

#### Runtime optimizations
```bash
# Use tmpfs for temporary files
docker run --tmpfs /tmp tpt-millennium

# Limit CPU usage
docker run --cpus=2 tpt-millennium
```

## Advanced Configuration

### Custom Docker Compose

Create `docker-compose.override.yml`:

```yaml
version: '3.8'
services:
  tpt-millennium:
    environment:
      - CUSTOM_VAR=value
    ports:
      - "8000:8000"  # For future web interface
    deploy:
      resources:
        limits:
          memory: 4G
        reservations:
          memory: 1G
```

### Building for Different Architectures

```bash
# Build for multiple platforms
docker buildx build \
  --platform linux/amd64,linux/arm64 \
  -t tpt-millennium \
  --push .
```

## Security Considerations

- **Non-root user**: Container runs as unprivileged user
- **Minimal base image**: Uses slim Python image
- **No unnecessary packages**: Only required dependencies installed
- **Regular updates**: Keep base images updated
- **Volume isolation**: Sensitive data isolated in volumes

## Contributing

When contributing, please:

1. Test your changes in the Docker environment
2. Update documentation if needed
3. Ensure Docker builds pass
4. Follow the existing patterns

## Support

- **Documentation**: [Main Documentation](../../)
- **Issues**: [GitHub Issues](https://github.com/tpt-millennium/tpt-millennium/issues)
- **Discussions**: [GitHub Discussions](https://github.com/tpt-millennium/tpt-millennium/discussions)
