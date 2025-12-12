# DockerTUI — Documentation

This folder contains the full documentation for the **DockerTUI**, a terminal user interface (TUI) built with the **Textual** framework.  
The application provides a simple way to view and control Docker containers — including those started through **docker-compose**.

See detailed docs in the other files:
- installation.md
- usage.md
- roadmap.md
- development.md


## Project Structure
```bash
docker_tui/
├── main.py
├── assets/
│   └── styles.css
├── backend/
│   └── docker_client.py
├── docs/
│   ├── installation.md
│   ├── roadmap.md
│   └── usage.py
├── utils/
├── views/
│   └── containers.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## Components
- **main.py**: Main entry point
- **views**: Containers list, exec panel, logs
- **widgets**: Action buttons, tables
- **backend**: Docker API integration
- **utils**: Parsing and helper functions
- **assets**: TUI CSS files

