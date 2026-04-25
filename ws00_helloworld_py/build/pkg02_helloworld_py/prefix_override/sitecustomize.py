import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/muwu27/ros2_tutorial/ws00_helloworld_py/install/pkg02_helloworld_py'
