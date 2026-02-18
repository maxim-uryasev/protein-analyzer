import time
import threading
from queue import Queue
from collections import defaultdict
from protein_analyzer import ProteinAnalyzer


class ProteinAnalyzerThreaded(ProteinAnalyzer):
    def __init__(self, fasta_file=None, num_threads=4):
        super().__init__(fasta_file)
        self.num_threads = num_threads
        self.lock = threading.Lock()
        self.total_counts = defaultdict(int)
        self.all_non_standard = set()
        self.processed_count = 0

    def worker(self, task_queue):
        while True:
            try:
                seq = task_queue.get(timeout=1)
                if seq is None:
                    break

                counts, non_std = self.analyze_sequence(seq)

                with self.lock:
                    for key, value in counts.items():
                        self.total_counts[key] += value
                    self.all_non_standard.update(non_std)
                    self.processed_count += 1

                    if self.processed_count % 1000 == 0:
                        print(f"Обработано {self.processed_count} последовательностей")

                task_queue.task_done()
            except:
                break

    def analyze_all(self):
        self.total_counts = defaultdict(int)
        self.all_non_standard = set()
        self.processed_count = 0

        task_queue = Queue()
        for seq in self.sequences:
            task_queue.put(seq)

        for _ in range(self.num_threads):
            task_queue.put(None)

        threads = []
        for _ in range(self.num_threads):
            thread = threading.Thread(target=self.worker, args=(task_queue,))
            thread.start()
            threads.append(thread)

        for thread in threads:
            thread.join()

        return self._format_results(self.total_counts, self.all_non_standard)


if __name__ == "__main__":
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ МНОГОПОТОЧНОЙ ВЕРСИИ")
    print("=" * 60)

    analyzer = ProteinAnalyzerThreaded("sample_1000.fasta", num_threads=4)
    analyzer.read_fasta()

    start_time = time.time()
    results = analyzer.analyze_all()
    end_time = time.time()

    analyzer.print_results(results)
    print(f"\nВремя выполнения (4 потока): {end_time - start_time:.3f} секунд")