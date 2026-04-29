# hello-snow
Snowflake Getting Started

## Code Style

- **Indentation**: 2 spaces (no tabs) for Python and YAML files
- Editor settings are enforced via `.editorconfig`

## Setup

1. Install dependencies:
   ```bash
   pip install snowflake-connector-python pyyaml
   ```

2. Copy and edit the configuration:
   ```bash
   cp config.yml config.local.yml
   # Edit config.local.yml with your Snowflake credentials
   ```

3. Run the hello script:
   ```bash
   python hello.py
   ```
