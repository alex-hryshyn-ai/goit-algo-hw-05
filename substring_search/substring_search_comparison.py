import json
import timeit
from libs.boyer_moore_search import boyer_moore_search
from libs.kmp_search import kmp_search
from libs.rabin_karp_search import rabin_karp_search


def load_text(filename):
    """Load text from file."""
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()


def measure_search_time(algorithm, text, pattern, iterations=1000):
    """Measure the time of the algorithm search."""
    timer = timeit.Timer(lambda: algorithm(text, pattern))
    time = timer.timeit(number=iterations)
    return time


def run_comparison():    
    article_1 = load_text('search_source/article_1.txt')
    article_2 = load_text('search_source/article_2.txt')
    
    # Search substrings
    patterns = {
        'existing_1': "алгоритм",
        'existing_2': "структури даних",
        'fictional_1': "вигаданий підрядок для тестування",
        'fictional_2': "неіснуючий текст xyz123"
    }
    
    # Search algorithms
    algorithms = {
        'Боєра-Мура': boyer_moore_search,
        'Кнута-Морріса-Пратта': kmp_search,
        'Рабіна-Карпа': rabin_karp_search
    }
    
    # Results
    results = {
        'metadata': {
            'iterations': 1000,
            'patterns': patterns,
            'articles': {
                'article_1': 'Використання алгоритмів у бібліотеках мов програмування',
                'article_2': 'Методи та структури даних для реалізації бази даних рекомендаційної системи'
            }
        },  
        'results': {}
    }
    
    print("Start testing substring search algorithms...")
    
    # Test for article 1
    print("\nArticle 1:")
    results['results']['article_1'] = {}
    
    for algo_name, algo_func in algorithms.items():
        print(f"\nTesting algorithm: {algo_name}")
        results['results']['article_1'][algo_name] = {}
        
        for pattern_key, pattern_value in patterns.items():
            time = measure_search_time(algo_func, article_1, pattern_value)
            results['results']['article_1'][algo_name][pattern_key] = time
            print(f"  {pattern_key} ('{pattern_value}'): {time:.6f} seconds")
    
    # Test for article 2
    print("\nArticle 2:")
    results['results']['article_2'] = {}
    
    for algo_name, algo_func in algorithms.items():
        print(f"\nTesting algorithm: {algo_name}")
        results['results']['article_2'][algo_name] = {}
        
        for pattern_key, pattern_value in patterns.items():
            time = measure_search_time(algo_func, article_2, pattern_value)
            results['results']['article_2'][algo_name][pattern_key] = time

    return results


def main():
    results = run_comparison()
    
    # Save results to JSON file
    with open('results.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()

