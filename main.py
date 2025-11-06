import requests
import os
import shutil


def download_picture(folder, file_name, url):
    file_path = os.path.join(folder, file_name)

    img_response = requests.get(url)
    img_response.raise_for_status()

    with open(file_path, "wb") as file:
        file.write(img_response.content)


def main():
    folder = "dogs"

    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.mkdir(folder)

    url = "https://random.dog/woof.json"
    params = {
        "filter": "mp4,webm",
    }

    for number in range(50):
        response = requests.get(url, params=params)
        response.raise_for_status()
        picture_link = response.json()["url"]
        picture_extension = os.path.splitext(picture_link)[1]
        file_name = f"dog_{number+1}{picture_extension}"
        download_picture(folder, file_name, picture_link)


if __name__ == '__main__':
    main()
