import pathlib as p
from file_replacer import *

target_dir = p.Path.home() / "Pictures"
target_suffix = ('.jpg', '.jpeg', '.png')

replace_file_with_suffix(target_suffix, target_dir=target_dir)