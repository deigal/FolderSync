import os
import time

def list_folder_contents(folder_name):
    contents = []

    for root, dirs, files in os.walk(folder_name):
        for name in dirs + files:
            item_path = os.path.join(root, name)
            metadata = {
                'name': name,
                'type': 'folder' if os.path.isdir(item_path) else 'file',
                'size': os.path.getsize(item_path),
                'last_modified': time.ctime(os.path.getmtime(item_path))
            }
            contents.append(metadata)
    
    return contents

def compare_folders_metadata(folder1_metadata, folder2_metadata):
    differences = []

    # Convert lists to dictionaries for easier comparison
    folder1_dict = {item['name']: item for item in folder1_metadata}
    folder2_dict = {item['name']: item for item in folder2_metadata}

    # Compare items in folder1 with folder2
    for name, item1 in folder1_dict.items():
        if name in folder2_dict:
            item2 = folder2_dict[name]
            if item1 != item2:
                differences.append({
                    'name': name,
                    'folder1': item1,
                    'folder2': item2
                })
        else:
            differences.append({
                'name': name,
                'folder1': item1,
                'folder2': None
            })

    # Check for items that are only in folder2
    for name, item2 in folder2_dict.items():
        if name not in folder1_dict:
            differences.append({
                'name': name,
                'folder1': None,
                'folder2': item2
            })

    return differences

# Example usage:
folder1_metadata = list_folder_contents('D:/Fotos')
folder2_metadata = list_folder_contents('H:/Fotos')
differences = compare_folders_metadata(folder1_metadata, folder2_metadata)
print(differences)