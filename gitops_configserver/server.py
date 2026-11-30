from flask import Flask
from gitops_configserver import configs
from gitops_configserver.extensions import config_provider


class ConfigServer:
    def __init__(self, config):
        self.config = config
        self.app = Flask(__name__)
        config_provider.init_app(self.app)
        self.app.register_blueprint(configs.views.blueprint)
        self.app.config["config"] = self.config

    def start(self):
        self.app.run(
            host=self.config.HOST,
            port=self.config.PORT,
            debug=self.config.DEBUG,
            use_reloader=self.config.USE_RELOADER,
        )
