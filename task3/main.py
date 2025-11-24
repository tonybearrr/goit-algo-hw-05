"""Compare substring search algorithms: Boyer-Moore, KMP, and Rabin-Karp."""
import timeit
from typing import List, Callable


def build_shift_table(pattern: str) -> dict:
    """Build the shift table for Boyer-Moore algorithm."""
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text: str, pattern: str) -> int:
    """Boyer-Moore substring search algorithm."""
    shift_table = build_shift_table(pattern)
    i = 0
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    return -1


def compute_lps(pattern: str) -> List[int]:
    """Compute longest prefix suffix array for KMP algorithm."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> int:
    """Knuth-Morris-Pratt substring search algorithm."""
    lps = compute_lps(pattern)
    i = j = 0
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


def polynomial_hash(s: str, base: int = 256, modulus: int = 101) -> int:
    """Compute polynomial rolling hash for Rabin-Karp."""
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        hash_value = (hash_value + ord(char) * (base ** (n - i - 1))) % modulus
    return hash_value


def rabin_karp_search(text: str, pattern: str) -> int:
    """Rabin-Karp substring search algorithm."""
    substring_length = len(pattern)
    text_length = len(text)
    base = 256
    modulus = 101

    if substring_length > text_length:
        return -1

    pattern_hash = polynomial_hash(pattern, base, modulus)
    text_hash = polynomial_hash(text[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(text_length - substring_length + 1):
        if pattern_hash == text_hash:
            if text[i:i + substring_length] == pattern:
                return i
        if i < text_length - substring_length:
            text_hash = (text_hash - ord(text[i]) * h_multiplier) % modulus
            text_hash = (text_hash * base + ord(text[i + substring_length])) % modulus
            if text_hash < 0:
                text_hash += modulus
    return -1


def benchmark_algorithm(
    algo: Callable[[str, str], int],
    text: str,
    pattern: str,
    repeat: int = 3,
    number: int = 5
) -> float:
    """Benchmark a search algorithm using timeit."""
    timer = timeit.Timer(lambda: algo(text, pattern))
    times = timer.repeat(repeat=repeat, number=number)
    return min(times) / number


def read_file(filepath: str) -> str:
    """Read text file content."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def main():
    """Run benchmark on article files."""
    article1 = read_file('article1.txt')
    article2 = read_file('article2.txt')

    patterns = {
        "existing": "структури даних",  # exists in both articles
        "fictional": "рудий кіт на дереві"  # does not exist
    }

    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search
    }

    articles = {
        "article1.txt": article1,
        "article2.txt": article2
    }

    print("\nSearch algorithms benchmark")
    print("=" * 50)

    results = {}
    for article_name, text in articles.items():
        print(f"\n{article_name} ({len(text)} chars)")
        print("-" * 50)
        results[article_name] = {}

        for pattern_type, pattern in patterns.items():
            print(f"\nPattern: '{pattern}' ({pattern_type})")
            results[article_name][pattern_type] = {}

            for algo_name, algo_func in algorithms.items():
                time_taken = benchmark_algorithm(algo_func, text, pattern)
                results[article_name][pattern_type][algo_name] = time_taken
                print(f"  {algo_name:15} {time_taken:.6f} sec")

    print("\n" + "=" * 50)
    print("[SUMMARY]: Average time across all tests")
    print("=" * 50)

    algo_totals = {name: 0.0 for name in algorithms}
    count = 0

    for article_name, article_results in results.items():
        for pattern_type, pattern_results in article_results.items():
            for algo_name, time_value in pattern_results.items():
                algo_totals[algo_name] += time_value
                count += 1

    for algo_name in algorithms:
        avg = algo_totals[algo_name] / (count / len(algorithms))
        print(f"{algo_name:15} {avg:.6f} sec (average)")

    fastest = min(algo_totals.items(), key=lambda x: x[1])
    print("\n" + "-" * 50)
    print(f"-----> [FASTEST ALGORITHM]: {fastest[0]} <-----\n")


if __name__ == "__main__":
    main()

