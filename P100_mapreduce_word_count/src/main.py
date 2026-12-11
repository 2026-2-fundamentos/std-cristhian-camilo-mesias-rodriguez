import shutil
import string
from pathlib import Path

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ACTIVITY_DIR / "data"
INPUT_DIR = ACTIVITY_DIR / "temp" / "input"
OUTPUT_DIR = ACTIVITY_DIR / "temp" / "output"
SUBMISSION_DIR = ACTIVITY_DIR / "submission"

N_COPIES = 1000


def initialize_folder(folder):
    """Crea la carpeta vacía (la borra primero si ya existe)."""
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)


def generate_file_copies(n):
    """Copia cada archivo de data/ n veces dentro de temp/input/."""
    for file in DATA_DIR.glob("*"):
        text = file.read_text(encoding="utf-8")
        for i in range(1, n + 1):
            new_file = INPUT_DIR / f"{file.stem}_{i:05d}.txt"
            new_file.write_text(text, encoding="utf-8")


def mapper(sequence):
    """Convierte cada línea en pares (palabra, 1)."""
    pairs_sequence = []
    for _, line in sequence:
        line = line.lower()
        line = line.translate(str.maketrans("", "", string.punctuation))
        line = line.replace("\n", "")
        words = line.split()
        pairs_sequence.extend([(word, 1) for word in words])
    return pairs_sequence


def reducer(pairs_sequence):
    """Suma los valores de las claves consecutivas iguales (entrada ordenada)."""
    result = []
    for key, value in pairs_sequence:
        if result and result[-1][0] == key:
            result[-1] = (key, result[-1][1] + value)
        else:
            result.append((key, value))
    return result


def hadoop(input_folder, output_folder, mapper, reducer):
    """Simula un job de Hadoop: lectura, map, shuffle & sort, reduce y escritura."""

    def read_records_from_input():
        sequence = []
        for file in input_folder.glob("*"):
            with open(file, "r", encoding="utf-8") as f:
                for line in f:
                    sequence.append((file, line))
        return sequence

    def shuffle_and_sort(pairs_sequence):
        return sorted(pairs_sequence)

    def fail_if_output_exists():
        if output_folder.exists():
            raise FileExistsError(
                f"La carpeta de salida '{output_folder}' ya existe. Bórrela antes de ejecutar el job."
            )
        output_folder.mkdir(parents=True)

    def save_results_to_output(result):
        with open(output_folder / "part-00000", "w", encoding="utf-8") as f:
            for key, value in result:
                f.write(f"{key}\t{value}\n")

    def create_success_file():
        (output_folder / "_SUCCESS").write_text("", encoding="utf-8")

    sequence = read_records_from_input()
    pairs_sequence = mapper(sequence)
    pairs_sequence = shuffle_and_sort(pairs_sequence)
    result = reducer(pairs_sequence)
    fail_if_output_exists()
    save_results_to_output(result)
    create_success_file()


def copy_output_to_submission(output_folder, submission_folder):
    initialize_folder(submission_folder)
    for file in output_folder.glob("*"):
        shutil.copy2(file, submission_folder)


def main():
    initialize_folder(INPUT_DIR)
    generate_file_copies(N_COPIES)

    # Igual que en Hadoop, la carpeta de salida no debe existir antes del job.
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)

    hadoop(
        input_folder=INPUT_DIR,
        output_folder=OUTPUT_DIR,
        mapper=mapper,
        reducer=reducer,
    )
    copy_output_to_submission(OUTPUT_DIR, SUBMISSION_DIR)


if __name__ == "__main__":
    main()
