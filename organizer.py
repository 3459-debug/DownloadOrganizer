from pathlib import Path
import argparse
import os
import shutil

CATEGORIES = {
    'Images': {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.svg', '.heic'},
    'Documents': {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.csv', '.ppt', '.pptx', '.md'},
    'Videos': {'.mp4', '.mov', '.mkv', '.avi', '.wmv', '.webm', '.m4v'},
    'Audio': {'.mp3', '.wav', '.flac', '.aac', '.m4a', '.ogg', '.wma'},
    'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'},
    'Installers': {'.exe', '.msi', '.msix', '.appx'},
}


def category_for(path):
    extension = path.suffix.lower()
    return next((name for name, extensions in CATEGORIES.items() if extension in extensions), 'Other')


def safe_destination(destination):
    if not destination.exists():
        return destination
    number = 1
    while True:
        candidate = destination.with_name(f'{destination.stem} ({number}){destination.suffix}')
        if not candidate.exists():
            return candidate
        number += 1


def organize(folder, move=False):
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        print(f'Skipping missing folder: {folder}')
        return 0
    count = 0
    for item in sorted(folder.iterdir(), key=lambda path: path.name.lower()):
        if not item.is_file():
            continue
        category = category_for(item)
        destination_folder = folder / category
        destination = safe_destination(destination_folder / item.name)
        print(f'{item.name}  ->  {category}/{destination.name}')
        if move:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
        count += 1
    return count


def default_folders():
    home = Path.home()
    desktop = Path(os.environ.get('USERPROFILE', str(home))) / 'Desktop'
    downloads = home / 'Downloads'
    # Windows OneDrive may redirect the Desktop folder.
    onedrive = os.environ.get('OneDrive')
    if onedrive and not desktop.exists():
        desktop = Path(onedrive) / 'Desktop'
    return [desktop, downloads]


def main():
    parser = argparse.ArgumentParser(description='Sort Desktop and Downloads files into folders by file type.')
    parser.add_argument('--move', action='store_true', help='Actually move files. Without this flag, only preview.')
    parser.add_argument('--folder', action='append', type=Path, help='Folder to organize (can be used more than once).')
    args = parser.parse_args()
    folders = args.folder or default_folders()
    if not args.move:
        print('PREVIEW ONLY — nothing will be moved. Run with --move to apply.\n')
    total = 0
    for folder in folders:
        print(f'\n{folder}')
        total += organize(folder, move=args.move)
    print(f'\n{total} file(s) ' + ('organized.' if args.move else 'would be organized.'))


if __name__ == '__main__':
    main()
