import unittest
import tempfile

from internal.utils import _get_files_path, _validate_path

class TestUtils(unittest.TestCase):

    
    def setUp(self):
        pass
    
    def test_get_files_path(self):
        pass


temp = tempfile.TemporaryDirectory()
print(temp)