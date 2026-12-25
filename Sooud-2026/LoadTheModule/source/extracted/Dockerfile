FROM --platform=linux/amd64 debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        linux-headers-6.1.0-50-amd64 \
        binutils \
        kmod \
        openssl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src
COPY main.c Makefile ./
COPY keys ./keys

CMD ["sh", "-c", "make KERNEL_BUILD_DIR=/lib/modules/$(uname -r)/build sign && ls -lh load_the_module.ko"]
