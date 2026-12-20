import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from chmod_calculator import octal_to_rwx, rwx_to_octal, explain
import pytest
def test_755(): assert octal_to_rwx("755")=="rwxr-xr-x"
def test_644(): assert octal_to_rwx("644")=="rw-r--r--"
def test_777(): assert octal_to_rwx(777)=="rwxrwxrwx"
def test_000(): assert octal_to_rwx("000")=="---------"
def test_600(): assert octal_to_rwx("600")=="rw-------"
def test_reverse(): assert rwx_to_octal("rwxr-xr-x")=="755"
def test_reverse_ls(): assert rwx_to_octal("-rw-r--r--")=="644"
def test_roundtrip():
    for o in ["400","640","751","2755"]:
        assert rwx_to_octal(octal_to_rwx(o))==o[-3:]
def test_bad_octal():
    with pytest.raises(ValueError): octal_to_rwx("789")
def test_bad_rwx():
    with pytest.raises(ValueError): rwx_to_octal("rwx")
def test_explain():
    r,lines=explain("755"); assert r=="rwxr-xr-x" and len(lines)==3
