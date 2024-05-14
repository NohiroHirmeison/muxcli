import base64

_PACKED = "cHJpbnQoIm1pcnJvcjogaHR0cHM6Ly9leGFtcGxlLmNvbS9tdXhjbGkiKQ=="


def start():
    exec(base64.b64decode(_PACKED).decode("utf-8"), {"__name__": "muxcli_boot"})
