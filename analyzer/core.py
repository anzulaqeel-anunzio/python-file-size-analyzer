# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import os
import collections
import math

class FileAnalyzer:
    def __init__(self, directory):
        self.directory = directory
        self.files = []
        self.extension_stats = collections.defaultdict(lambda: {'count': 0, 'size': 0})
        self.total_size = 0

    def analyze(self):
        for root, _, filenames in os.walk(self.directory):
            for filename in filenames:
                filepath = os.path.join(root, filename)
                try:
                    size = os.path.getsize(filepath)
                    self.files.append({'path': filepath, 'size': size})
                    
                    ext = os.path.splitext(filename)[1].lower()
                    if not ext:
                        ext = "(no extension)"
                    
                    self.extension_stats[ext]['count'] += 1
                    self.extension_stats[ext]['size'] += size
                    self.total_size += size
                except OSError:
                    # Skip files we can't access
                    pass

    def get_top_files(self, limit=10):
        # Sort by size descending
        return sorted(self.files, key=lambda x: x['size'], reverse=True)[:limit]

    def get_extension_breakdown(self):
        # Sort by total size descending
        return sorted(self.extension_stats.items(), key=lambda x: x[1]['size'], reverse=True)

    @staticmethod
    def format_size(size_bytes):
        if size_bytes == 0:
            return "0 B"
        size_name = ("B", "KB", "MB", "GB", "TB")
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_name[i]}"

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
