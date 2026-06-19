import os
import shutil


def organize_files(folder_path):

    files = os.listdir(folder_path)

    categories = {

        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"],

        "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx", ".csv"],

        "Music": [".mp3", ".wav", ".aac", ".flac", ".m4a"],

        "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],

        "Python Files": [".py"]

    }

    for file in files:

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            for folder_name, extensions in categories.items():

                if file.lower().endswith(tuple(extensions)):

                    destination_folder = os.path.join(folder_path, folder_name)

                    if not os.path.exists(destination_folder):

                        os.makedirs(destination_folder)

                    shutil.move(file_path, destination_folder)

                    break
def main():
    folder_path = input("Enter the folder path:")
    organize_files(folder_path)
    print("Files organized successfully!")
if __name__ == "__main__":
    main()
    