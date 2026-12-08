#!/usr/bin/python3
"""Create and deploy a web_static archive."""

import importlib.util
import os


def _load_helper(filename, module_name):
    """Load a deployment helper from this repository."""
    path = os.path.join(os.path.dirname(__file__), filename)
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def deploy():
    """Create an archive and distribute it to the web servers."""
    pack_module = _load_helper("1-pack_web_static.py", "pack_web_static")
    deploy_module = _load_helper(
        "2-do_deploy_web_static.py", "deploy_web_static")

    archive_path = pack_module.do_pack()
    if archive_path is None:
        return False
    return deploy_module.do_deploy(archive_path)
