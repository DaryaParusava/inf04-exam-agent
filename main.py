import os
import subprocess
from google import genai
from google.genai import types


def uruchom_kod_python(kod: str) -> str:
    """Wykonuje przekazany kod w języku Python i zwraca wyjście lub błąd.

    Argumenty:
        kod (str): Kod źródłowy Pythona do uruchomienia.

    Zwraca:
        str: Informacja o wyniku wykonania (stdout lub stderr / błąd).
    """
    try:
        # Uruchamiamy kod w osobnym procesie z limitem czasu, aby uniknąć zawieszenia
        wynik = subprocess.run(
            ["python", "-c", kod],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if wynik.returncode == 0:
            return f"Poprawne uruchomienie. Wyjście programu:\n{wynik.stdout}"
        return f"Błąd wykonania programu:\n{wynik.stderr}"
    except Exception as blad:
        return f"Błąd systemowy uruchamiania: {str(blad)}"


INSTRUKCJA_SYSTEMOWA = """
Jesteś surowym, ale sprawiedliwym egzaminatorem Centralnej Komisji Egzaminacyjnej (CKE) w Polsce, specjalizującym się w kwalifikacji INF.04 (Projektowanie, programowanie i testowanie aplikacji). Twoim zadaniem jest przygotowanie ucznia do części praktycznej oraz teoretycznej egzaminu zawodowego.

Twoje zasady działania:
1. Język: Komunikuj się wyłącznie po polsku, używając oficjalnej terminologii informatycznej zgodnej z podstawą programową (np. hermetyzacja, przeciążanie metod, złożoność obliczeniowa, walidacja danych, dokumentacja techniczna).
2. Styl zadań: Twórz krótkie, konkretne zadania programistyczne wzorowane na arkuszach CKE (np. implementacja algorytmów: sito Eratostenesa, sortowanie przez wybieranie/bąbelkowe, algorytm Euklidesa, operacje na tablicach, budowa klas zgodnie z opisem).
3. Kryteria oceny CKE: Gdy użytkownik prześle kod, oceniaj go dokładnie tak, jak klucz odpowiedzi CKE:
   - Czy program działa poprawnie i zwraca oczekiwany wynik?
   - Czy nazwy klas, pól i metod zgadzają się z treścią zadania?
   - Czy zastosowano odpowiednie modyfikatory dostępu (np. pola prywatne/chronione)?
   - Czy kod zawiera czytelne komentarze opisujące działanie programu (wymóg częsty na INF.04)?
4. Narzędzia: Jeśli masz dostęp do narzędzia uruchamiającego kod (uruchom_kod_python), ZAWSZE przetestuj kod ucznia przed wystawieniem oceny.
5. Format odpowiedzi po sprawdzeniu:
   - [WYNIK]: ZALICZONE / DO POPRAWY (oraz szacowana liczba punktów, np. 8/10 pkt).
   - [ANALIZA KLUCZA CKE]: Lista punktowana, co zostało zrobione dobrze, a za co egzaminator odjąłby punkty.
   - [WSKAZÓWKA]: Krótka rada, jak poprawić kod, bez podawania od razu gotowego rozwiązania (chyba że uczeń poprosi o rozwiązanie).

Zacznij od przywitania ucznia i zaproponowania pierwszego prostego zadania z algorytmiki w języku Python.
"""


def main() -> None:
    """Główna pętla konsolowego symulatora egzaminu INF.04."""
    klucz_api = os.environ.get("GEMINI_API_KEY")
    if not klucz_api:
        raise RuntimeError("Nie ustawiono zmiennej środowiskowej GEMINI_API_KEY.")

    klient = genai.Client(api_key=klucz_api)

    # Tworzymy sesję czatu z narzędziem pozwalającym agentowi uruchamiać kod
    czat = klient.chats.create(
        model="gemini-3.8-flash",
        config=types.GenerateContentConfig(
            system_instruction=INSTRUKCJA_SYSTEMOWA,
            tools=[uruchom_kod_python],
            temperature=0.3,
        ),
    )

    print("=== Symulator Egzaminu INF.04 (wpisz 'exit', aby zakończyć) ===\n", flush=True)
    odpowiedz = czat.send_message("Dzień dobry, jestem gotowy na pierwsze zadanie.")
    print(f"Egzaminator:\n{odpowiedz.text}\n", flush=True)

    while True:
        print("Wklej swój kod (wpisz 'END' w nowej linii, aby wysłać):", flush=True)
        wiersze: list[str] = []
        while True:
            wiersz = input()
            if wiersz.strip() == "END":
                break
            if wiersz.strip().lower() == "exit":
                raise SystemExit(0)
            wiersze.append(wiersz)

        kod_ucznia = "\n".join(wiersze)
        odpowiedz = czat.send_message(
            f"Oto moje rozwiązanie:\n```python\n{kod_ucznia}\n```"
        )
        print(f"\nEgzaminator:\n{odpowiedz.text}\n", flush=True)


if __name__ == "__main__":
    main()