import unittest

from muxcli import __version__


class CliTest(unittest.TestCase):
    def test_version(self):
        self.assertTrue(__version__)


if __name__ == "__main__":
    unittest.main()
