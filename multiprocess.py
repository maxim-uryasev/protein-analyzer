import time
import multiprocessing
from collections import defaultdict
from protein_analyzer import ProteinAnalyzer


class ProteinAnalyzerProcess(ProteinAnalyzer):
    def __init__(self, fasta_file=None, num_processes=4):
        super().__init__(fasta_file)
        self.num_processes = num_processes

    @staticmethod
    def _process_chunk(chunk_data):
        analyzer = ProteinAnalyzer()
        chunk_results = []
        for seq in chunk_data:
            counts, non_std = analyzer.analyze_sequence(seq)
            chunk_results.append((counts, non_std))
        return chunk_results

    def analyze_all(self):
        chunk_size = max(1, len(self.sequences) // self.num_processes)
        chunks = [self.sequences[i:i + chunk_size]
                  for i in range(0, len(self.sequences), chunk_size)]

        with multiprocessing.Pool(processes=self.num_processes) as pool:
            results = pool.map(self._process_chunk, chunks)

        total_counts = defaultdict(int)
        all_non_standard = set()

        for chunk_result in results:
            for counts, non_std in chunk_result:
                for key, value in counts.items():
                    total_counts[key] += value
                all_non_standard.update(non_std)

        return self._format_results(total_counts, all_non_standard)


if __name__ == "__main__":
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ МНОГОПРОЦЕССНОЙ ВЕРСИИ")
    print("=" * 60)

    analyzer = ProteinAnalyzerProcess("sample_1000.fasta", num_processes=4)
    analyzer.read_fasta()

    start_time = time.time()
    results = analyzer.analyze_all()
    end_time = time.time()

    analyzer.print_results(results)
    print(f"\nВремя выполнения (4 процесса): {end_time - start_time:.3f} секунд")