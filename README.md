<img width="822" height="1040" alt="image" src="https://github.com/user-attachments/assets/c49593f7-6983-43c1-8b71-3d14d4a630d4" />

<img width="987" height="876" alt="image" src="https://github.com/user-attachments/assets/7f3653b3-259e-4f22-9f4e-9550e93e28e9" />

<img width="746" height="655" alt="image" src="https://github.com/user-attachments/assets/3bf4a832-a70a-4bc3-92a4-177b57c64b20" />

# structuror ```bash
  ____  _____ ____  _   _  ____ _____ _   _ ____   ___  ____  
 / ___||_   _|  _ \| | | |/ ___|_   _| | | |  _ \ / _ \|  _ \ 
 \___ \  | | | |_) | | | | |     | | | | | | |_) | | | | |_) |
  ___) | | | |  _ <| |_| | |___  | | | |_| |  _ <| |_| |  _ < 
 |____/  |_| |_| \_\\___/ \____| |_|  \___/|_| \_\\___/|_| \_\
                                                              
           -- by Morgan PIERREFEU --     ```
# STRUCTUROR  
**High-Precision Directory Reconnaissance Tool**

STRUCTUROR is a terminal-native, high-signal CLI utility engineered to **map, filter, and extract intelligence from directory structures** with surgical precision.  
It is designed for developers who demand **clarity, speed, and zero cognitive noise** when inspecting a codebase.

---

## Mission Overview

STRUCTUROR operates as a **command-center interface** for filesystem exploration.  
It allows you to:

- Visualize directory hierarchies with a clean tree representation
- Filter files by extension with sniper-grade accuracy
- Suppress irrelevant or sensitive paths
- Read file contents directly from the terminal
- Reconfigure scope dynamically without restarting

No GUI. No clutter. 
---

## Capabilities

### 1. Tree View — *Structural Intelligence*
- Recursive directory mapping
- Adjustable depth control
- Optional inline file previews (first 5 lines)
- Visual connectors (`├──`, `└──`) for immediate spatial comprehension

### 2. Precision Filtering — *Signal over Noise*
- **Whitelist extensions** (`py`, `js`, `html`, etc.)
- **Blacklist files/folders** (`.env`, `secrets`, `node_modules`, etc.)
- Built-in permanent ignore list:
  - `__pycache__`
  - `venv`
  - `.git`
  - `.idea`
  - `node_modules`

### 3. Intel Extraction — *Direct File Reading*
- Read one or multiple files in a single command
- UTF-8 safe
- Clear separators for each file
- Graceful handling of missing or unreadable files

### 4. Runtime Configuration
- Change working directory on the fly
- Extend ignore rules dynamically
- No restart required

---

## Deployment

### Requirements
- **Python 3.x**
- Terminal with Unicode support

### Installation

Install the only external dependency:

```bash
pip install colorama
