ARG GITOPS_CONFIGSERVER_VERSION
FROM python:3.14-slim

ARG CONFIG_DIR=/config
ENV GITOPS_CONFIGSERVER_VERSION=${GITOPS_CONFIGSERVER_VERSION}
ENV CONFIG_DIR=${CONFIG_DIR}

RUN mkdir -p ${CONFIG_DIR} \
  && pip install gitops-configserver

EXPOSE 8002

WORKDIR ${CONFIG_DIR}

ENTRYPOINT ["gitops-configserver", "server"]
# CMD ["server", "--config_dir=\${CONFIG_DIR}"]
