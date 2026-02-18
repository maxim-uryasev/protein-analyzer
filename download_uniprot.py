import requests
import time


def download_fasta(query="insulin", output_file="uniprot_insulin.fasta", total_sequences=100000):
    base_url = "https://rest.uniprot.org/uniprotkb/search"
    batch_size = 500  # скачиваем по 500 записей за раз

    print(f"Скачиваю {total_sequences} последовательностей для '{query}'...")

    with open(output_file, 'w') as f:
        for start in range(0, total_sequences, batch_size):
            params = {
                'query': query,
                'format': 'fasta',
                'size': batch_size,
                'offset': start
            }

            print(f"Скачиваю записи {start + 1}-{start + batch_size}...")
            response = requests.get(base_url, params=params)
            response.raise_for_status()

            f.write(response.text)

            time.sleep(1)  # пауза, чтобы не нагружать сервер

    print(f"Готово! Сохранено в {output_file}")
    return output_file


if __name__ == "__main__":
    download_fasta()