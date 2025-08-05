import os
import sys
import requests
import json
from zipfile import ZipFile

def download_zip_file(url, output_dir):
    response = requests.get(url,stream=True)
    os.makedirs(output_dir, exist_ok=True)
    print("run")
    if response.status_code == 200:
        filename = os.path.join(output_dir, "downloaded.zip")
        with open(filename,"wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        print(f"Downloaded zip file : {filename}")
        return filename
    else:
        print("Uncsessfull")
        raise Exception(f"Failed to download file. Status coe {response.status_code}")
    
def extract_zip_file(zip_filename, output_dir):
    print("Extracting the zip file")
    with ZipFile(zip_filename, "r") as zip_file:
        zip_file.extractall(output_dir)
    
    print(f"Extracted files written to : {output_dir}")
    print("Removing the zip file")
    os.remove(zip_filename)

def fix_json_dict(output_dir):
    # imported json at first
    file_path = os.path.join(output_dir,"dict_artists.json")
    with open(file_path, "r") as f:
        data = json.load(f)

    with open(os.path.join(output_dir, "fixed_da.json"), "w", encoding="utf-8") as f_out:
        for key, value in data.items():
            record = {"id": key, "related ids": value}
            json.dump(record, f_out, ensure_ascii=False)
            f_out.write("\n")
        print("Removing the original file")
        os.remove(file_path)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Extraction path is required")
        print("Exame Usage:")
        print("python3 execute.py /home/prajwal/Data/Extraction")
    else:
        try:
            print("Starting Extraction Engine...")
            EXTRACT_PATH = sys.argv[1]
            KAGGLE_URL = "https://storage.googleapis.com/kaggle-data-sets/1993933/3294812/bundle/archive.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20250728%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20250728T015851Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=71f977fd824c2acbf1e8931739412d6fe466e7561d0e9411d36f30b3c0e3796b230c71b0c1e4c5838291fb42503f6cbad77f789e6c36c20756812d55720fdb5931d96db479fbdbcff68c261497fe40534d10e7a3a1ff45a4cee552fe786e0ebef62dc8314bf4f3c866f595a31ba7b95de02b04bf1ac3aefff84a14d7de0d313c6ee0636f7e616d7e796045150d3c9e4c9bac2949c7470688be96a58be5bcf0126f417be4f05d69ef39a3d34320aefb932a4ac2ef560e20aaf4e3c617fe03fad4d73e756c5badaee52115d21845c10ec34ce77ae7b93e1d87ebcaf3829267a62531e459a8bda21a6e864bb179dfc36db8631d9017425bc3db4e8a471b049ee047"
            zip_filename = download_zip_file(KAGGLE_URL,EXTRACT_PATH)
            extract_zip_file(zip_filename, EXTRACT_PATH)
            fix_json_dict(EXTRACT_PATH)
            print("Extraction Sucessfully Complete!!!")
        except Exception as e:
            print(f"Error: {e}")
