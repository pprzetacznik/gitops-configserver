# GitOps Configserver

[![gitops-configserver Release](https://github.com/pprzetacznik/gitops-configserver/actions/workflows/release.yml/badge.svg)](https://github.com/pprzetacznik/gitops-configserver/actions/workflows/release.yml)
[![gitops-configserver Test](https://github.com/pprzetacznik/gitops-configserver/actions/workflows/test.yml/badge.svg)](https://github.com/pprzetacznik/gitops-configserver/actions/workflows/test.yml)
[![PyPI version](https://badge.fury.io/py/gitops-configserver.svg)](https://pypi.org/project/gitops-configserver/)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/gitops-configserver)](https://pypi.org/project/gitops-configserver/)
[![Documentation Status](https://readthedocs.org/projects/gitops-configserver/badge/?version=latest)](https://gitops-configserver.readthedocs.io/en/latest/?badge=latest)

[Dockerhub](https://hub.docker.com/repository/docker/pprzetacznik/gitops_configserver/general)

Inspired by puppet, kustomized and GitOps practices.

## Planned features

* multitenant templates
* hieradata variables
* template plugins
* flask rest service
* gitsync for config repository synchronization in web mode

## Usage

```
$ python -m gitops_configserver.cli config_gen -h
usage: cli.py config_gen [-h] --config_dir CONFIG_DIR

options:
  -h, --help            show this help message and exit
  --config_dir CONFIG_DIR
                        Config directory
```

Example target repository:
* see `config` directory for example configuration with templates,
* https://github.com/pprzetacznik/gitops-configserver-tests

```
$ python -m gitops_configserver.cli server --config_dir=config
...
$ curl http://localhost:8002/configs
{"tenants":["tenant1"]}
$ curl -X GET \
    -H "Content-type: application/json" \
    -H "Accept: application/json" \
    -d "{\"environment\": \"prod\"}" \
    http://localhost:8002/configs/tenant1/template1.tpl
```

## Using cli for generating config

```
$ pip install -e .
$ gitops-configserver \
      template_gen \
      --config_dir=resources/test_config \
      --tenant_name=tenant2 \
      --template_name=build_variants.yaml \
      --facts='{"environment": "test"}' > result1.txt
$ cat result1.txt
build:
  my_application:
    - env: test
      os: ubuntu22.04
      python: 3.12
    - env: test
      os: ubuntu22.04
      python: 3.13
    - env: test
      os: ubuntu24.04
      python: 3.12
    - env: test
      os: ubuntu24.04
      python: 3.13
    - env: dev
      os: ubuntu18.04
      python: python3.8
```

## Setting up GitHub tokens

* Go to Setting -> Developer Settings -> Fine-grained personal access tokens
* Create a token with following settings:
  * `Only select repositories` and select your repository
  * `Repository permissions` and select `Content`

Set the token as `$GH_PAT` in your local environment.

## Docker container

Building
```bash
$ ./run.sh build_docker
```

Running
```bash
$ ./run.sh run_docker
gitops_configserver.config: INFO     Started
 * Serving Flask app 'gitops_configserver.server'
 * Debug mode: off
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8002
 * Running on http://172.17.0.2:8002
werkzeug    : INFO     Press CTRL+C to quit
```

Run from dockerhub
```
$ docker run -it --rm \
    -v $(pwd)/config:/config \
    -p 8002:8002 \
    pprzetacznik/gitops_configserver:1.5.20261201023643 \
    --config_dir=/config \
    1.5.20261201022128
```

## Precommit run

Run all precommit rules
```
$ pre-commit run --all-files --verbose
```
Run only precommit for black
```
$ pre-commit run black --all-files --verbose
```

## Publish new release

```
$ git tag v1.0
$ git push origin v1.0
```
