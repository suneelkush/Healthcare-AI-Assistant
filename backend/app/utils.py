import os


def load_documents(data_path):
    docs = []

    for file in os.listdir(data_path):
        file_path = os.path.join(data_path, file)

        if file.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

                docs.append({
                    "text": text,
                    "source": file
                })

    return docs
