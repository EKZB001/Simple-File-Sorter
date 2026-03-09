from pathlib import Path
import shutil

type = {
    'images': ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg', '.webp', '.tiff', '.ico', '.heic', '.raw', '.jfif'],
    'documents': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.odt', '.rtf', '.csv', '.md', '.epub', '.pages', '.numbers', '.key'],
    'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.vob', '.m4v', '.3gp', '.mpeg'],
    'audio': ['.mp3', '.wav', '.aac', '.flac', '.ogg', '.m4a', '.wma', '.aiff', '.mid', '.midi'],
    'archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.iso', '.tgz'],
    'executables': ['.exe', '.msi', '.jar', '.whl', '.msix', '.bin', '.sh', '.bat', '.com', '.app', '.deb', '.rpm'],
    'code': ['.py', '.html', '.css', '.js', '.ipynb', '.R', '.dart', '.cs', '.java', '.cpp', '.c', '.h', '.php', '.sql', '.go', '.rs', '.ts', '.swift', '.kt', '.rb', '.json', '.xml', '.yml', '.yaml'],
    'design': ['.psd', '.ai', '.xd', '.fig', '.sketch', '.indd'],
    'fonts': ['.ttf', '.otf', '.woff', '.woff2', '.fnt'],
    'other': []
}

def get_path():
    path = input("Enter the path to the folder:  ")
    return path


def sort_files(path):
    p = Path(path)
    for x in p.iterdir():
        if x.is_file():
            extension = x.suffix.lower()
            for category, extensions in type.items():
                if extension in extensions:
                    destination = p / category
                    destination.mkdir(exist_ok=True)
                    shutil.move(str(x), str(destination / x.name))
                    break
            else:
                destination = p / 'other'
                destination.mkdir(exist_ok=True)
                shutil.move(str(x), str(destination / x.name))

sort_files(get_path())


