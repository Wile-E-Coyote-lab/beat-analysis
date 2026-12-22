FROM mcr.microsoft.com/devcontainers/python:3.11

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ffmpeg \
        libsndfile1 \
        openssh-server \
        rsync \
    && mkdir -p /run/sshd \
    && rm -rf /var/lib/apt/lists/*