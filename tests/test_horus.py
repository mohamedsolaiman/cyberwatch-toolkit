import os
import pytest
import sys
 
# setting path
sys.path.append('..')
import horus

def test_cyberwatch():
  os.system('python3 horus.py')
