import pathlib as p
from file_replacer import *

desktop_path = p.Path.home() / "Desktop"
pictures_path = p.Path.home() / "Pictures"
videos_path = p.Path.home() / "Videos"

picture_suffixes = {('.jpg', '.jpeg', '.png') : pictures_path}
video_suffixes = {('.mp4',) : videos_path}

picture_strings = {'螢幕擷取畫面' : pictures_path / 'Screenshots', 'ENDFIELD_SHARE' : pictures_path / 'ENDFIELD'}

print('organizing...')

replace_file_with_suffix(picture_suffixes, desktop_path)
replace_file_with_suffix(video_suffixes, desktop_path)

replace_file_with_string(picture_strings, pictures_path)

print('organize finished.')