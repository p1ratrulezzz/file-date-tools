"""
File Dates Tools - Restore file dates from metadata
This package provides tools to restore file creation and modification dates from:
- Google Takeout JSON metadata
- EXIF metadata in photos
- Filenames with date patterns
"""
__version__ = "1.0.0"
__author__ = "File Dates Tools Contributors"
__license__ = "MIT"
# Экспортируем основные функции
from .google_takeout_dates import main as google_takeout_main
from .set_file_dates import main as set_file_dates_main  
from .process_all_dates import main as process_all_main
__all__ = [
    "google_takeout_main",
    "set_file_dates_main",
    "process_all_main",
]
