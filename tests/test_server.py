from time import sleep
from threading import Thread
from pytest import fixture
import requests
from gitops_configserver.config import Config
from gitops_configserver.server import ConfigServer


@fixture(scope="session")
def config():
    config = Config()
    config.CONFIG_DIR = "resources/test_config"
    config.USE_RELOADER = False
    return config


def my_thread(my_server):
    print("Running server")
    my_server.start()
    print("Stop server")


@fixture(autouse=True, scope="session")
def server_app(config):
    my_server = ConfigServer(config)
    Thread(target=my_thread, args=(my_server,), daemon=True).start()

    ctx = my_server.app.test_request_context()
    ctx.push()
    sleep(3)

    yield my_server

    ctx.pop()


def test_server(server_app, config):
    response = requests.get(f"http://{config.HOST}:{config.PORT}/configs")
    response_json = response.json()
    print(response_json)
    assert response_json
