# TPT Millennium - Docker Container
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONHASHSEED=random
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    # GUI dependencies for PyQt6
    libxcb-xinerama0 \
    libxcb-icccm4 \
    libxcb-image0 \
    libxcb-keysyms1 \
    libxcb-randr0 \
    libxcb-render-util0 \
    libxcb-shape0 \
    libxkbcommon-x11-0 \
    libxcb-cursor0 \
    libxcb-xfixes0 \
    # Qt6 dependencies
    libqt6gui6 \
    libqt6widgets6 \
    libqt6core6 \
    libgl1-mesa-glx \
    libegl1-mesa \
    libx11-xcb1 \
    libxcb-glx0 \
    # Additional dependencies
    libgomp1 \
    libgfortran5 \
    # Build tools
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Create application user
RUN useradd --create-home --shell /bin/bash tpt

# Set work directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p exports logs test_reports && \
    chown -R tpt:tpt /app

# Switch to non-root user
USER tpt

# Set environment variables for Qt
ENV QT_QPA_PLATFORM=offscreen
ENV XDG_RUNTIME_DIR=/tmp/runtime-tpt
ENV DISPLAY=:99

# Create directories for user
RUN mkdir -p /tmp/runtime-tpt

# Expose ports if needed (for future web interface)
# EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.path.insert(0, '.'); from main import main; print('Health check passed')" || exit 1

# Default command
CMD ["python", "main.py"]

# Labels for metadata
LABEL org.opencontainers.image.title="TPT Millennium"
LABEL org.opencontainers.image.description="Theoretical Problems Toolkit - Computational exploration of major mathematical problems"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.authors="TPT Millennium Project"
LABEL org.opencontainers.image.source="https://github.com/tpt-millennium/tpt-millennium"
LABEL org.opencontainers.image.licenses="MIT"
