FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -y \
    python3 python3-pip git \
    openjdk-11-jdk unzip zip \
    build-essential

RUN pip3 install buildozer cython

WORKDIR /project
