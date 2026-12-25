import pathlib as p

desktop = p.Path.home() / "Desktop"

def replace_file_with_suffix(target_dic : dict, source_dir = desktop, parents = True, exist_ok = True):

    if len(target_dic) == 0:
        raise ValueError("target dic is empty.") 
      
    source_dir.mkdir(parents = parents, exist_ok = exist_ok)
    for dir in set(target_dic.values()):
        dir.mkdir(parents = parents, exist_ok = exist_ok)

    #print(f"start organize: {source_dir.resolve()}")

    for sufs,target_dir in target_dic.items():
        if type(sufs) == str:
            sufs = (sufs,)
        elif type(sufs) not in (tuple, list):
            raise ValueError('suffix should be tuple,list or string.')
        
        for suf in sufs:
            for file in source_dir.glob(f"*{suf.lower()}"):
                if file.is_file():
                    file.replace(target_dir / file.name)
                    #print(f"replace file: {file.name} to dir {target_dir}")

    #print(" organize finish.")

def main():
    pass

if __name__ == '__main__' :
    main()