import requests
import os
import shutil

def download_picture(folder, filename, url):
    file_path = os.path.join(folder, filename)
    response = requests.get(url)
    response.raise_for_status()
    with open(file_path, 'wb') as file:
        file.write(response.content)


def main():
    folder = "dogs"
    if os.path.exists(folder):
        shutil.rmtree(folder)
    if not os.path.isdir(folder):
        os.mkdir(folder)
    url = "https://random.dog/woof.json"
    payload = {"filter": "mp4,webm"}
    for number in range(50):
        response = requests.get(url, params=payload)
        response.raise_for_status()
        picture_link = response.json()["url"] 
        split_tup = os.path.splitext(picture_link)
        picture_extension = split_tup[1]
        filename = f"dogs_{number}{picture_extension}"
        download_picture(folder, filename, picture_link)


if __name__ == '__main__':
    main()