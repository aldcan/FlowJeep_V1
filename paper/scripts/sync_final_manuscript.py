# -*- coding: utf-8 -*-
"""
sync_final_manuscript.py

Synchronizes the latest cleaned manuscript (with updated flowchart, aligned Ch2,
and professionally formatted academic tables) across all workspace destinations.
"""

import os
import shutil

SRC = os.path.join("paper", "manuscripts", "Final Manuscript - 3101_tables_cleaned.docx")
TARGETS = [
    "Final Manuscript - 3101.docx",
    os.path.join("paper", "manuscripts", "Final Manuscript - 3101.docx"),
    os.path.join("paper", "manuscripts", "Final Manuscript - 3101_updated.docx"),
    os.path.join("paper", "manuscripts", "Final Manuscript - 3101_flowchart_updated.docx")
]

def sync_all():
    if not os.path.exists(SRC):
        print(f"Source not found: {SRC}")
        return False
    all_success = True
    for dst in TARGETS:
        try:
            shutil.copy2(SRC, dst)
            print(f"SUCCESS: Synchronized -> {dst}")
        except PermissionError:
            print(f"LOCKED: {dst} is currently open in Microsoft Word. Close Word to sync.")
            all_success = False
        except Exception as e:
            print(f"ERROR: Could not copy to {dst}: {e}")
            all_success = False
    return all_success

if __name__ == "__main__":
    sync_all()
