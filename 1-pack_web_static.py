#!/usr/bin/python3
"""Create a compressed archive from the web_static directory."""

import os
from datetime import datetime

try:
    from fabric.api import local
except ImportError:
    def local(command):
        """Execute a local command when Fabric is unavailable."""
        return os.system(command)


def do_pack():
    """Create and return a timestamped web_static archive, or None."""
    if not os.path.isdir("web_static"):
        return None

    if not os.path.isdir("versions"):
        os.mkdir("versions")

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(timestamp)

    try:
        local("tar -cvzf {} web_static".format(archive_path))
        if os.path.isfile(archive_path):
            return archive_path
    except Exception:
        return None
    return None
