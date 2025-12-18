import importlib


def test_imports():
    importlib.import_module("src.github_model")
    importlib.import_module("src.local_model")
    importlib.import_module("src.physics_engine")