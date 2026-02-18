import random
from Bio import SeqIO


def create_samples(input_fasta="uniprot_insulin.fasta", output_dir=".", sizes=[100, 1000, 10000]):
    sequences = []
    for record in SeqIO.parse(input_fasta, "fasta"):
        sequences.append((record.id, str(record.seq)))

    print(f"Всего доступно {len(sequences)} последовательностей")

    for size in sizes:
        if size <= len(sequences):
            sample = random.sample(sequences, size)
            output_file = f"sample_{size}.fasta"

            with open(output_file, 'w') as f:
                for seq_id, seq in sample:
                    f.write(f'>{seq_id}\n{seq}\n')

            print(f"Создан файл {output_file} с {size} последовательностями")
        else:
            print(f"Недостаточно данных для выборки размером {size}")


if __name__ == "__main__":
    create_samples()
