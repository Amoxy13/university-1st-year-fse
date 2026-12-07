def decode_rle(seq):
    """Декодирует RLE-последовательность (например, 8A -> AAAAAAAA)."""
    decoded = []
    i = 0
    while i < len(seq):
        if seq[i].isdigit():
            count = int(seq[i])
            decoded.append(seq[i + 1] * count)
            i += 2
        else:
            decoded.append(seq[i])
            i += 1
    return "".join(decoded)


def load_sequences(filename):
    """Загружает данные о белках из файла sequences.txt."""
    proteins = {}  # словарь: название_белка -> (организм, цепочка)
    proteins_list = []  # список для сохранения порядка при поиске
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip('\r\n')
            if not line:
                continue
            parts = line.split('\t')
            if len(parts) >= 3:
                name, organism, seq = parts[0], parts[1], decode_rle(parts[2])
                proteins[name] = (organism, seq)
                proteins_list.append((name, organism, seq))
    return proteins, proteins_list


def main():
    proteins_dict, proteins_list = load_sequences('sequences.txt')
    separator = "-" * 74

    with open('commands.txt', 'r', encoding='utf-8') as cmd_file, \
         open('genedata.txt', 'w', encoding='utf-8') as out_file:

        # Заголовок выходного файла
        out_file.write("Ivan Ivanov\n")
        out_file.write("Genetic Searching\n")

        op_num = 1
        for line in cmd_file:
            line = line.strip('\r\n')
            if not line:
                continue

            parts = line.split('\t')
            command = parts[0]
            num_str = f"{op_num:03d}"

            if command == "search":
                raw_query = parts[1]
                query = decode_rle(raw_query)
                out_file.write(f"{num_str}\tsearch\t{query}\n")
                out_file.write("organism\t\t\t\tprotein\n")

                found = False
                for name, organism, seq in proteins_list:
                    if query in seq:
                        out_file.write(f"{organism}\t\t{name}\n")
                        found = True
                if not found:
                    out_file.write("NOT FOUND\n")

            elif command == "diff":
                p1_name, p2_name = parts[1], parts[2]
                out_file.write(f"{num_str}\tdiff\t{p1_name}\t{p2_name}\n")
                out_file.write("amino-acids difference:\n")

                missing = [p for p in (p1_name, p2_name) if p not in proteins_dict]
                if missing:
                    out_file.write(f"MISSING:\t{', '.join(missing)}\n")
                else:
                    seq1 = proteins_dict[p1_name][1]
                    seq2 = proteins_dict[p2_name][1]
                    min_len = min(len(seq1), len(seq2))
                    # Считаем различия на общей длине + разницу в длинах цепочек
                    diff_count = sum(1 for i in range(min_len) if seq1[i] != seq2[i])
                    diff_count += abs(len(seq1) - len(seq2))
                    out_file.write(f"{diff_count}\n")

            elif command == "mode":
                p_name = parts[1]
                out_file.write(f"{num_str}\tmode\t{p_name}\n")
                out_file.write("amino-acid occurs:\n")

                if p_name not in proteins_dict:
                    out_file.write(f"MISSING:\t{p_name}\n")
                else:
                    seq = proteins_dict[p_name][1]
                    counts = {}
                    for acid in seq:
                        counts[acid] = counts.get(acid, 0) + 1
                    # Сортируем: сначала по убыванию частоты (-x[1]), затем по алфавиту (x[0])
                    best_acid, max_count = min(counts.items(), key=lambda x: (-x[1], x[0]))
                    out_file.write(f"{best_acid}\t\t\t{max_count}\n")

            out_file.write(f"{separator}\n")
            op_num += 1


if __name__ == "__main__":
    main()
