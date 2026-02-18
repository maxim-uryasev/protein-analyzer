def create_test_fasta(filename="test.fasta", num_sequences=5):
    with open(filename, 'w') as f:
        for i in range(num_sequences):
            f.write(f">test_sequence_{i}\n")
            if i == 0:
                f.write("MVLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSFPTTKTYFPHF\n")
            elif i == 1:
                f.write("MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKT\n")
            elif i == 2:
                f.write(
                    "MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH\n")
            else:
                f.write("MVLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSFPTTKTYFPHF\n")

    print(f"Создан тестовый файл {filename}")
    return filename


if __name__ == "__main__":
    create_test_fasta()