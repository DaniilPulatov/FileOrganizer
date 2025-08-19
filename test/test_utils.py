import os
import pathlib
import unittest
import tempfile

from internal.utils import _get_files_path, _validate_path


class TestUtils(unittest.TestCase):

    
    def setUp(self):
        self.ext_list = [".pdf", ".txt", ".odt", ".go", ".py"]
        
    
    def test_get_files_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            fileLoop = len(self.ext_list)
            dirLoop = 3
            tmp_path = pathlib.Path(tmpdir)

            # create some files
            for i in range(fileLoop):
                (tmp_path / f"file{self.ext_list[i]}").write_text("hello")
            

            # create a subdirectory
            for i in range(dirLoop):
                (tmp_path / f"subdir_{i}").mkdir()

            files_only = _get_files_path(str(tmp_path), dirs=False)
            with_dirs = _get_files_path(str(tmp_path), dirs=True)

            self.assertEqual(len(with_dirs), fileLoop+dirLoop)
            self.assertEqual(len(files_only), fileLoop)

    def test_validate_path(self):
        correctPath = os.getcwd()

        incorrectPath = correctPath[1:] # without slash
        notExisting = os.path.join(correctPath, "someRandomName", "haha", "chinaUas")
        notAdir = tempfile.NamedTemporaryFile(prefix="temp_")
        
        self.assertIsNone(_validate_path(correctPath))
        with self.assertRaises(NotADirectoryError):
            _validate_path(os.path.join(tempfile.gettempdir(), notAdir.name))
        with self.assertRaises(FileNotFoundError):
            _validate_path(notExisting)
        with self.assertRaises(FileNotFoundError):
            _validate_path(incorrectPath)
       
        
                
if __name__ == "__main__":
    unittest.main()