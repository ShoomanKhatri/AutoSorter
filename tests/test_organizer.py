import os
from organize_downloads import get_category

def test_get_category():
    assert get_category("picture.jpg") == "Images"
    assert get_category("document.pdf") == "PDFs"
    assert get_category("archive.zip") == "ZIPs"
    assert get_category("notes.txt") == "Docs"
    assert get_category("file.unknownext") == "Others"

if __name__ == "__main__":
    test_get_category()
    print("All tests passed!")