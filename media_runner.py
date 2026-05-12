#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "kabesmedia.settings")

    from django.core.management import execute_from_command_line

    print("Zachary 的本地服务已启动，一切正常...")
    execute_from_command_line(sys.argv)
