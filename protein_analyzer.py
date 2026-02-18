from Bio import SeqIO
import time
from collections import defaultdict
import threading
import multiprocessing
from queue import Queue


class ProteinAnalyzer:
    AMINO_CLASSES = {
        'hydrophobic': set('AILMFWYV'),
        'hydrophilic_neutral': set('STCNQ'),
        'hydrophilic_positive': set('KRH'),
        'hydrophilic_negative': set('DE'),
    }

    STANDARD_AA = set('ACDEFGHIKLMNPQRSTVWY')

    def __init__(self, fasta_file=None):
        self.fasta_file = fasta_file
        self.sequences = []
        self.ids = []

    def read_fasta(self, file_path=None):
        if file_path:
            self.fasta_file = file_path

        if not self.fasta_file:
            raise ValueError("Не указан путь к FASTA файлу")

        self.sequences = []
        self.ids = []

        for record in SeqIO.parse(self.fasta_file, "fasta"):
            self.ids.append(record.id)
            self.sequences.append(str(record.seq).upper())

        print(f"Загружено {len(self.sequences)} последовательностей")
        return self.sequences

    def analyze_sequence(self, sequence):
        counts = {
            'hydrophobic': 0,
            'hydrophilic_neutral': 0,
            'hydrophilic_positive': 0,
            'hydrophilic_negative': 0,
            'non_standard': 0,
            'total': len(sequence)
        }

        non_standard_chars = set()

        for aa in sequence:
            if aa in self.AMINO_CLASSES['hydrophobic']:
                counts['hydrophobic'] += 1
            elif aa in self.AMINO_CLASSES['hydrophilic_neutral']:
                counts['hydrophilic_neutral'] += 1
            elif aa in self.AMINO_CLASSES['hydrophilic_positive']:
                counts['hydrophilic_positive'] += 1
            elif aa in self.AMINO_CLASSES['hydrophilic_negative']:
                counts['hydrophilic_negative'] += 1
            elif aa not in self.STANDARD_AA:
                counts['non_standard'] += 1
                non_standard_chars.add(aa)

        return counts, non_standard_chars

    def analyze_all(self):
        total_counts = defaultdict(int)
        all_non_standard = set()

        for seq in self.sequences:
            counts, non_std = self.analyze_sequence(seq)
            for key, value in counts.items():
                total_counts[key] += value
            all_non_standard.update(non_std)

        return self._format_results(total_counts, all_non_standard)

    def _format_results(self, total_counts, all_non_standard):
        total_aa = total_counts['total']

        percentages = {}
        if total_aa > 0:
            percentages['hydrophobic'] = (total_counts['hydrophobic'] / total_aa * 100)
            percentages['hydrophilic_neutral'] = (total_counts['hydrophilic_neutral'] / total_aa * 100)
            percentages['hydrophilic_positive'] = (total_counts['hydrophilic_positive'] / total_aa * 100)
            percentages['hydrophilic_negative'] = (total_counts['hydrophilic_negative'] / total_aa * 100)
            percentages['non_standard'] = (total_counts['non_standard'] / total_aa * 100)
        else:
            for key in ['hydrophobic', 'hydrophilic_neutral', 'hydrophilic_positive', 'hydrophilic_negative',
                        'non_standard']:
                percentages[key] = 0

        result = {
            'total_sequences': len(self.sequences),
            'total_amino_acids': total_aa,
            'hydrophobic': total_counts['hydrophobic'],
            'hydrophilic_neutral': total_counts['hydrophilic_neutral'],
            'hydrophilic_positive': total_counts['hydrophilic_positive'],
            'hydrophilic_negative': total_counts['hydrophilic_negative'],
            'non_standard': total_counts['non_standard'],
            'non_standard_chars': all_non_standard,
            'percentages': percentages
        }
        return result

    def print_results(self, results):
        print("\n" + "=" * 60)
        print("РЕЗУЛЬТАТЫ АНАЛИЗА")
        print("=" * 60)
        print(f"Всего последовательностей: {results['total_sequences']}")
        print(f"Всего аминокислот: {results['total_amino_acids']}")
        print("\nПодсчет по классам:")
        print(f"  Гидрофобные: {results['hydrophobic']} ({results['percentages']['hydrophobic']:.2f}%)")
        print(
            f"  Гидрофильные нейтральные: {results['hydrophilic_neutral']} ({results['percentages']['hydrophilic_neutral']:.2f}%)")
        print(
            f"  Гидрофильные положительные: {results['hydrophilic_positive']} ({results['percentages']['hydrophilic_positive']:.2f}%)")
        print(
            f"  Гидрофильные отрицательные: {results['hydrophilic_negative']} ({results['percentages']['hydrophilic_negative']:.2f}%)")
        print(f"  Нестандартные символы: {results['non_standard']} ({results['percentages']['non_standard']:.2f}%)")

        if results['non_standard_chars']:
            print(f"\nНестандартные символы: {', '.join(sorted(results['non_standard_chars']))}")


if __name__ == "__main__":
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ ОДНОПОТОЧНОЙ ВЕРСИИ")
    print("=" * 60)

    analyzer = ProteinAnalyzer("test.fasta")

    analyzer.read_fasta()

    start_time = time.time()
    results = analyzer.analyze_all()
    end_time = time.time()

    analyzer.print_results(results)
    print(f"\nВремя выполнения: {end_time - start_time:.3f} секунд")