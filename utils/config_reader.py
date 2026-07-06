from pathlib import Path
import yaml


class ConfigReader:
    ROOT = Path(__file__).resolve().parents[1]

    @staticmethod
    def load_yaml(file_path: Path):
        with open(file_path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    @classmethod
    def get_config(cls):
        config = cls.load_yaml(cls.ROOT / "config" / "config.yaml")

        env = config["environment"]

        env_config = cls.load_yaml(
            cls.ROOT / "config" / "environments" / f"{env}.yaml"
        )

        return {
            **config,
            **env_config
        }