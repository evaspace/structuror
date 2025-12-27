import os
from colorama import init, Fore, Style

init(autoreset=True)

bn = r"""
  ____  _____ ____  _   _  ____ _____ _   _ ____   ___  ____  
 / ___||_   _|  _ \| | | |/ ___|_   _| | | |  _ \ / _ \|  _ \ 
 \___ \  | | | |_) | | | | |     | | | | | | |_) | | | | |_) |
  ___) | | | |  _ <| |_| | |___  | | | |_| |  _ <| |_| |  _ < 
 |____/  |_| |_| \_\\___/ \____| |_|  \___/|_| \_\\___/|_| \_\
                                                              
           -- by Morgan PIERREFEU --                        
"""

def p_b():
    print(f"{Fore.MAGENTA}{Style.BRIGHT}{bn}{Style.RESET_ALL}")

def g_i(q, d=None):
    p = f"{Fore.CYAN}{q} {Style.DIM}({d}){Style.RESET_ALL}: " if d else f"{Fore.CYAN}{q}: {Style.RESET_ALL}"
    i = input(p).strip()
    return i if i else d

def r_f(fl):
    print(f"\n{Fore.YELLOW}{'='*40}")
    print(f"      READING {len(fl)} FILES")
    print(f"{'='*40}{Style.RESET_ALL}\n")
    for f in fl:
        if not os.path.exists(f):
            print(f"{Fore.RED}X NOT FOUND: {f}{Style.RESET_ALL}")
            continue
        print(f"{Fore.CYAN}>>> {f} <<<{Style.RESET_ALL}")
        try:
            with open(f, 'r', encoding='utf-8') as o:
                print(f"{Style.DIM}{o.read()}{Style.RESET_ALL}")
        except Exception:
            print(f"{Fore.RED}[Error reading file]{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'-'*40}{Style.RESET_ALL}")

def t(p, px, sc, m, ig, w, cd=0):
    if cd > m: return
    try:
        r = sorted([x for x in os.listdir(p) if x not in ig and not x.startswith('.')])
    except PermissionError:
        return

    l = []
    for x in r:
        fp = os.path.join(p, x)
        if os.path.isdir(fp):
            l.append(x)
        elif not w or any(x.endswith(s) for s in w):
            l.append(x)

    n = len(l)
    for i, e in enumerate(l):
        fp = os.path.join(p, e)
        il = (i == n - 1)
        cn = "└── " if il else "├── "
        
        if os.path.isdir(fp):
            print(f"{px}{cn}{Fore.BLUE}{Style.BRIGHT}{e}{Style.RESET_ALL}")
            nx = px + ("    " if il else "│   ")
            t(fp, nx, sc, m, ig, w, cd + 1)
        else:
            print(f"{px}{cn}{Fore.GREEN}{e}{Style.RESET_ALL}")
            if sc:
                nx = px + ("    " if il else "│   ")
                try:
                    with open(fp, 'r', encoding='utf-8') as f:
                        ln = f.readlines()
                        for j, x in enumerate(ln):
                            if j >= 5: 
                                print(f"{nx}    {Fore.YELLOW}...{Style.RESET_ALL}")
                                break
                            print(f"{nx}    {Style.DIM}{x.rstrip()}{Style.RESET_ALL}")
                except:
                    pass

if __name__ == "__main__":
    p_b()
    wd = "."
    ig = ["__pycache__", "venv", ".git", ".idea", "node_modules"]

    while True:
        print(f"\n{Fore.WHITE}{Style.BRIGHT}--- MENU ---{Style.RESET_ALL}")
        print(f"1. {Fore.GREEN}Tree View{Style.RESET_ALL} (Structure)")
        print(f"2. {Fore.BLUE}Read Files{Style.RESET_ALL} (Specific content)")
        print(f"3. {Fore.YELLOW}Config{Style.RESET_ALL} (Current path: {wd})")
        print(f"0. {Fore.RED}Exit{Style.RESET_ALL}")
        
        c = input(f"\n{Fore.CYAN}Choice > {Style.RESET_ALL}").strip()

        if c == '1':
            dp = int(g_i("Max depth", "10"))
            sc = g_i("Show content preview?", "n").lower() == 'y'
            
            ix = g_i("Only show ext (e.g. py js)", "")
            w = [f".{x}" if not x.startswith(".") else x for x in ix.split()] if ix else []
            
            hx = g_i("Hide files/folders (e.g. .env secrets)", "")
            ni = ig[:] + hx.split() if hx else ig

            print(f"\n{Fore.MAGENTA}--- TREE START ---{Style.RESET_ALL}")
            t(wd, "", sc, dp, ni, w)
            
        elif c == '2':
            print(f"{Fore.DIM}Enter file paths separated by space (relative to {wd}){Style.RESET_ALL}")
            rw = input(f"{Fore.CYAN}Files > {Style.RESET_ALL}").strip()
            if rw:
                fl = [os.path.join(wd, x) for x in rw.split()]
                r_f(fl)
                
        elif c == '3':
            wd = g_i("Set Working Directory", wd)
            ni = g_i("Add to ignore list (comma sep)", "")
            if ni: ig.extend([x.strip() for x in ni.split(',')])
            print(f"{Fore.GREEN}Updated Ignore List:{Style.RESET_ALL} {ig}")
            
        elif c == '0':
            break