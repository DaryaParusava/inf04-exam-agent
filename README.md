# Dokumentacja projektu: Symulator Egzaminu INF.04 (AI Agent)

## 1. Cel i opis projektu
Projekt **Symulator Egzaminu INF.04** to aplikacja konsolowa napisana w języku **Python**, pełniąca rolę interaktywnego asystenta i egzaminatora przygotowującego do części praktycznej oraz teoretycznej egzaminu zawodowego w kwalifikacji **INF.04** (*Projektowanie, programowanie i testowanie aplikacji*).

Agent AI (oparty na oficjalnym SDK `google-genai`) generuje zadania zgodne ze specyfikacją egzaminacyjną Centralnej Komisji Egzaminacyjnej (CKE), uruchamia kod przesłany przez użytkownika za pomocą dedykowanego narzędzia (`uruchom_kod_python`), analizuje poprawność działania oraz ocenia zgodność z kryteriami oceniania w języku polskim.

---

## 2. Struktura projektu
```text
inf04_agent/
├── main.py                  # Główny plik aplikacji z logiką agenta AI i pętlą konsolową
└── dokumentacja_inf04.md    # Dokumentacja techniczna oraz instrukcja użytkownika
```

---

## 3. Architektura i komponenty systemu
System składa się z czterech głównych elementów:

1. **Moduł klienta AI (`genai.Client` i `chats.create`)**
   * Nawiązuje połączenie z API Gemini przy użyciu klucza przekazanego w zmiennej środowiskowej `GEMINI_API_KEY`.
   * Utrzymuje historię konwersacji (kolejne zadania, przesłane rozwiązania oraz wskazówki) i zarządza wywołaniami narzędzi.
2. **Instrukcja systemowa (`INSTRUKCJA_SYSTEMOWA`)**
   * Definiuje rolę egzaminatora CKE, wymusza komunikację w języku polskim z użyciem oficjalnego słownictwa branżowego (np. *hermetyzacja*, *walidacja danych*, *złożoność obliczeniowa*, *dokumentacja techniczna*).
   * Określa kryteria oceny zgodne z kluczem CKE oraz ustandaryzowany format odpowiedzi:
     * `[WYNIK]` — status zaliczenia oraz szacowana liczba punktów,
     * `[ANALIZA KLUCZA CKE]` — szczegółowe zestawienie mocnych stron i błędów,
     * `[WSKAZÓWKA]` — sugestia naprawy bez podawania gotowego rozwiązania.
3. **Narzędzie wykonawcze (`uruchom_kod_python`)**
   * Funkcja zarejestrowana w konfiguracji modelu jako narzędzie (*tool calling*).
   * Uruchamia przesłany przez użytkownika kod w odizolowanym podprocesie (`subprocess.run(["python", "-c", kod], ...)`) z limitem czasu wykonania `5` sekund (`timeout=5`).
   * Przechwytuje standardowe wyjście (`stdout`) lub komunikat o błędzie (`stderr`) i przekazuje je z powrotem do modelu przed wystawieniem oceny.
4. **Interfejs konsolowy (`main()`)**
   * Obsługuje komunikację z użytkownikiem w terminalu.
   * Umożliwia wprowadzanie wieloliniowego kodu źródłowego aż do wpisania słowa kluczowego `END` w nowej linii oraz zakończenie programu komendą `exit`.

---

## 4. Wymagania środowiskowe i instalacja

### Wymagania wstępne
* **System operacyjny:** Windows 10/11, macOS lub Linux.
* **Środowisko uruchomieniowe:** Python w wersji **3.10** lub nowszej.
* **Dostęp do API:** Aktywny klucz API Gemini (`GEMINI_API_KEY`) wygenerowany w Google AI Studio.

### Instalacja bibliotek
W terminalu w katalogu projektu zainstaluj wymagany pakiet:
```bash
pip install google-genai
```

---

## 5. Konfiguracja i uruchomienie

1. Ustaw zmienną środowiskową `GEMINI_API_KEY` w aktywnej sesji terminala:
   * **Windows (PowerShell):**
     ```powershell
     $env:GEMINI_API_KEY="TWOJ_KLUCZ_API"
     ```
   * **Windows (CMD):**
     ```cmd
     set GEMINI_API_KEY=TWOJ_KLUCZ_API
     ```
   * **Linux / macOS:**
     ```bash
     export GEMINI_API_KEY="TWOJ_KLUCZ_API"
     ```
2. Uruchom aplikację:
   ```bash
   python main.py
   ```

---

## 6. Instrukcja użytkowania
1. Po uruchomieniu skrypt wyświetla nagłówek powitalny oraz pierwsze zadanie programistyczne wygenerowane przez egzaminatora.
2. Wpisz lub wklej rozwiązanie w języku Python w oknie terminala.
3. Aby wysłać kod do sprawdzenia, przejdź do nowej linii, wpisz **`END`** i zatwierdź klawiszem `Enter`.
4. Agent uruchomi przesłany kod za pomocą narzędzia `uruchom_kod_python`, zweryfikuje wynik i przedstawi ocenę według klucza CKE.
5. Aby zakończyć działanie aplikacji, wpisz `exit` i naciśnij `Enter`.

---

## 7. Bezpieczeństwo i ograniczenia
* **Ochrona klucza API:** Klucz `GEMINI_API_KEY` należy przechowywać wyłącznie w zmiennych środowiskowych lub pliku `.env` wykluczonym z kontroli wersji (`.gitignore`). Nie wolno umieszczać go bezpośrednio w kodzie źródłowym.
* **Wykonywanie kodu:** Narzędzie `uruchom_kod_python` przeznaczone jest do lokalnych testów edukacyjnych. Uruchamianie niezaufanego kodu pochodzącego z zewnętrznych źródeł wymaga dodatkowej izolacji (np. kontenera Docker).
* **Limit czasu wykonania:** Każde uruchomienie kodu użytkownika jest przerywane po `5` sekundach (`timeout=5`), co zabezpiecza aplikację przed zawieszeniem w przypadku nieskończonej pętli.

---

## 8. Możliwości dalszego rozwoju
* **Rozszerzenie o bazę arkuszy CKE (RAG):** Dodanie lokalnego repozytorium z wymaganiami z oficjalnych arkuszy egzaminacyjnych INF.04 z poprzednich lat.
* **Eksport raportów z oceną:** Dodanie narzędzia zapisującego historię zadań oraz uzyskane punkty do pliku tekstowego lub raportu `.md`.
* **Interfejs graficzny:** Przeniesienie aplikacji z konsoli do prostego interfejsu webowego (np. w bibliotece Streamlit).
