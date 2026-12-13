"""Verify, list or copy the selected case sources. Requires Python 3.9+."""
import argparse
import csv
import hashlib
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
SCOPE = ROOT / '07-Research-Notes/Manifests/review_scope.csv'
GROUPS = ('01-Primary-Evidence', '02-Police-Records', '03-Sworn-Testimony')


def selection():
    """Only explicitly selected paths can enter a review."""
    selected = {}
    seen = set()
    with SCOPE.open(encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            path = Path(row['file_path'])
            flag = row['first_pass']
            if (not path.parts or path.parts[0] not in GROUPS or '..' in path.parts
                    or path in seen or flag not in ('yes', 'no')):
                raise ValueError(f'Invalid scope row for {path}')
            seen.add(path)
            if flag == 'yes':
                selected[path] = row['sha256']
    if not selected or len(set(selected.values())) != len(selected):
        raise ValueError('Selection is empty or contains duplicate file content')
    return selected


def verify(root, files):
    for path, expected in files.items():
        source = root / path
        if source.resolve() != source or not source.is_file():
            raise ValueError(f'Missing or redirected file: {path}')
        if hashlib.sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Checksum mismatch: {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--list', action='store_true', help='Print selected paths, one per line')
    mode.add_argument('--export', type=Path, metavar='DIRECTORY',
                      help='Copy checked files into a new folder outside this repository')
    args = parser.parse_args()
    try:
        files = selection()
        verify(ROOT, files)
        if args.list:
            print(*(p.as_posix() for p in files), sep='\n')
            return
        if args.export is not None:
            target = args.export.expanduser().resolve()
            if target.is_relative_to(ROOT) or target.exists():
                raise ValueError('Choose a new directory outside the repository')
            target.mkdir(parents=True)
            for path in files:
                (target / path).parent.mkdir(exist_ok=True, parents=True)
                copyfile(ROOT / path, target / path)
            verify(target, files)
            print(f'Export verified at {target}')
        print(f'Checked {len(files)} files against the first-pass manifest.')
    except (OSError, ValueError, KeyError, csv.Error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
