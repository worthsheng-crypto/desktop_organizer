import pathlib as p
from file_replacer import *

pictures_path = p.Path.home() / "Pictures"
videos_path = p.Path.home() / "Videos"

picture_suffixes = {('.jpg', '.jpeg', '.png') : pictures_path}
video_suffixes = {('.mp4') : videos_path}

print('organizing...')
replace_file_with_suffix(picture_suffixes)
replace_file_with_suffix(video_suffixes)
print('organize finished.')