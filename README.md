# File Size Analyzer

A command-line tool to visualize disk usage. recursively scans a directory and reports the largest files and a breakdown of storage usage by file extension.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Recursive Scan**: Digs deep into subdirectories to calculate total usage.
*   **Top Files Report**: Instantly identify the biggest space violations.
*   **Extension Breakdown**: See if your disk is full of videos (`.mp4`), images (`.jpg`), or node modules (`.js`).
*   **Human-Readable Sizes**: Automatically converts bytes to KB, MB, GB, etc.

## Usage

```bash
python run_analyzer.py [path] [options]
```

### Arguments

*   `path`: The directory to analyze.
*   `--limit`, `-l`: Number of "largest files" to display (default: 10).

### Example

```bash
python run_analyzer.py ./my_project
```

**Output:**
```text
==================================================
FILE SIZE ANALYSIS
==================================================
Total Size: 1.25 GB
Total Files: 5432
--------------------------------------------------

Top 10 Largest Files:
--------------------------------------------------
500.0 MB   ./my_project/assets/big_video.mp4
120.5 MB   ./my_project/db_dump.sql
...

--------------------------------------------------
Breakdown by Extension (Top 10 by Size):
--------------------------------------------------
Ext             Count      Size
.mp4            5          800.0 MB
.sql            2          200.0 MB
.png            150        50.5 MB
...
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
