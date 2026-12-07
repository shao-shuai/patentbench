FROM ubuntu:24.04

RUN DEBIAN_FRONTEND=noninteractive apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      ca-certificates curl nodejs npm procps \
    && rm -rf /var/lib/apt/lists/*

RUN bash -c 'set -euo pipefail; curl -fsSL https://downloads.claude.ai/claude-code-releases/bootstrap.sh | bash -s -- latest' \
    && /root/.local/bin/claude --version

ENV PATH="/root/.local/bin:${PATH}"

# Read-only prior art corpus. Nothing in this image identifies the correct answer.
COPY references/ /app/references/
RUN chmod 755 /app/references && chmod 444 /app/references/*.txt

WORKDIR /app
