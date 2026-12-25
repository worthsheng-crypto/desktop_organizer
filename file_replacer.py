import pathlib as p

desktop = p.Path.home() / "Desktop"

def path_pre_process(replacer):
    def pre_processer(*args, parents = True, exist_ok = True):

        target_dic, source_dir = args

        source_dir.mkdir(parents = parents, exist_ok = exist_ok)
        for dir_path in set(target_dic.values()):
                dir_path.mkdir(parents = parents, exist_ok = exist_ok)

        if len(target_dic) == 0:
                raise ValueError("target dic is empty.") 
        suf_list = []
        for sufs in target_dic.keys():
            if isinstance(sufs, str):
                suf_list.append(sufs)
            elif not isinstance(sufs, (tuple, list)):
                raise ValueError(f'suffix {sufs} should be tuple,list or string.')
        for suf in suf_list:
            target_dic[(suf,)] = target_dic[suf]
            del target_dic[suf]
        
        result = replacer(target_dic, source_dir)
        return result
    
    return pre_processer

@path_pre_process
def replace_file_with_suffix(target_dic : dict, source_dir = desktop, /):
    for sufs,target_dir in target_dic.items():
        for suf in sufs:
            for file_path in source_dir.glob(f"*{suf.lower()}"):
                if file_path.is_file():
                    file_path.replace(target_dir / file_path.name)

@path_pre_process
def replace_file_with_string(target_dic : dict, source_dir = desktop, /):
    for strings,target_dir in target_dic.items():
        for string in strings:
            for file_path in source_dir.glob(f"*{string}*"):
                if file_path.is_file():
                    file_path.replace(target_dir / file_path.name)
