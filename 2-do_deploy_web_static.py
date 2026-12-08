#!/usr/bin/python3
"""Distribute a web_static archive to the configured web servers."""

import os

try:
    from fabric.api import env, put, run
except ImportError:
    class _Environment:
        """Minimal environment used when Fabric is unavailable."""
        hosts = []

    env = _Environment()

    def put(local_path, remote_path):
        """Report that no remote upload mechanism is available."""
        raise RuntimeError("Fabric is not available")

    def run(command):
        """Report that no remote command mechanism is available."""
        raise RuntimeError("Fabric is not available")


env.hosts = [
    host for host in (
        os.getenv("HBNB_WEB01"),
        os.getenv("HBNB_WEB02"),
    ) if host
]


def do_deploy(archive_path):
    """Upload and activate an archive on every configured web server."""
    if not archive_path or not os.path.isfile(archive_path):
        return False

    archive_name = os.path.basename(archive_path)
    release_name = os.path.splitext(archive_name)[0]
    release_path = "/data/web_static/releases/{}".format(release_name)
    temporary_path = "/tmp/{}".format(archive_name)

    try:
        put(archive_path, temporary_path)
        run("mkdir -p {}".format(release_path))
        run("tar -xzf {} -C {}".format(temporary_path, release_path))
        run("rm {}".format(temporary_path))

        run("if [ -d {0}/web_static ]; then "
            "mv {0}/web_static/* {0}/; "
            "rm -rf {0}/web_static; fi".format(release_path))
        run("rm -rf /data/web_static/current")
        run("ln -s {}/ /data/web_static/current".format(release_path))
        return True
    except Exception:
        return False
