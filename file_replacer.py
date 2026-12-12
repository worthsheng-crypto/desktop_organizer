import pathlib as p

desktop = p.Path.home() / "Desktop"

def replace_file_with_suffix(target_suffix : tuple, source_dir = desktop, target_dir = desktop, 
                 parents = True, exist_ok = True):
    
    source_dir.mkdir(parents = parents, exist_ok = exist_ok)
    target_dir.mkdir(parents = parents, exist_ok = exist_ok)

    if len(target_suffix) == 0:
        raise ValueError("target suffix tuple is empty.")

    print(f"start organize: {source_dir.resolve()}")

    for suf in target_suffix:
        for file in source_dir.glob(f"*{suf}"):
            if file.is_file():
                file.replace(target_dir / file.name)
                print(f"replace file: {file.name} to dir {target_dir}")

    print(" organize finish.")

def main():
    pass

if __name__ == '__main__' :
    main()