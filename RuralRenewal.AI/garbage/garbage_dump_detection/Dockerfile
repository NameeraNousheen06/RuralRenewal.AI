# Use a valid CPU-compatible PyTorch base image
FROM pytorch/pytorch:1.7.1-cpu

# Set environment variables for CPU (no CUDA or cuDNN needed)
ENV CMAKE_PREFIX_PATH="$(dirname $(which conda))/../"

# Install necessary dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsm6 \
    libxext6 \
    git \
    ninja-build \
    libglib2.0-0 \
    libxrender-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install MMCV (CPU version)
RUN pip install mmcv-full==latest+torch1.12.1+cpu -f https://download.openmmlab.com/mmcv/dist/index.html

# Install MMDetection
RUN git clone https://github.com/open-mmlab/mmdetection.git /mmdetection
WORKDIR /mmdetection
RUN pip install -r requirements/build.txt
RUN pip install --no-cache-dir -e .
