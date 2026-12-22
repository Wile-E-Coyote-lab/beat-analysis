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

RUN python3 -m pip install --upgrade pip \
    && python3 -m pip install --no-deps demucs==4.0.0 \
    && python3 -m pip install \
        torch==2.2.2 \
        torchaudio==2.2.2 \
        dora-search \
        einops \
        julius \
        openunmix \
        pyyaml \
        tqdm \
        soundfile \
        basic-pitch==0.3.3
