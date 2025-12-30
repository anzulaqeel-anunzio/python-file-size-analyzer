# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from analyzer.core import FileAnalyzer

def main():
    parser = argparse.ArgumentParser(description="Recursively analyze file sizes in a directory.")
    parser.add_argument("path", help="Directory path to analyze")
    parser.add_argument("--limit", "-l", type=int, default=10, help="Number of largest files to show")

    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"Error: Directory '{args.path}' does not exist.")
        sys.exit(1)

    print(f"Scanning '{args.path}'... this may take a moment.")
    analyzer = FileAnalyzer(args.path)
    analyzer.analyze()

    print("\n" + "=" * 50)
    print("FILE SIZE ANALYSIS")
    print("=" * 50)
    print(f"Total Size: {FileAnalyzer.format_size(analyzer.total_size)}")
    print(f"Total Files: {len(analyzer.files)}")
    print("-" * 50)

    print(f"\nTop {args.limit} Largest Files:")
    print("-" * 50)
    for f in analyzer.get_top_files(args.limit):
        size_str = FileAnalyzer.format_size(f['size'])
        path_str = f['path']
        # Truncate path if too long for display? For now just print it.
        print(f"{size_str:<10} {path_str}")

    print("-" * 50)
    print(f"\nBreakdown by Extension (Top 10 by Size):")
    print("-" * 50)
    print(f"{'Ext':<15} {'Count':<10} {'Size'}")
    
    ext_stats = analyzer.get_extension_breakdown()
    for ext, stats in ext_stats[:10]:
        size_str = FileAnalyzer.format_size(stats['size'])
        print(f"{ext:<15} {stats['count']:<10} {size_str}")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
