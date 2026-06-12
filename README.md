# Jung PDF Translator 📚

Automatyczne tłumaczenie angielskich dokumentów PDF na polski z wykorzystaniem Claude API Anthropic.

Specjalizuje się w tekstach jungowskich i psychologii analitycznej - zachowuje dokładność terminologii technicznej i psychologicznych koncepcji.

## Funkcjonalność ✨

- ✅ Ekstrakcja tekstu z plików PDF
- ✅ Tłumaczenie angielski → polski za pomocą Claude API
- ✅ Zachowanie formatowania i struktur
- ✅ Zapis wyniku do pliku Word (.docx)
- ✅ Obsługa dużych dokumentów (podział na części)
- ✅ Wymaga jedynie API key do Claude'a

## Wymagania 📋

- Python 3.8+
- Klucz API Anthropic (Claude)
- Zainstalowane biblioteki (patrz: requirements.txt)

## Instalacja 🚀

### 1. Klonowanie repozytorium

```bash
git clone https://github.com/rafalnowakkrk-beep/t-umacz-jung-pdf.git
cd t-umacz-jung-pdf
```

### 2. Stworzenie wirtualnego środowiska (zalecane)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# lub
venv\Scripts\activate  # Windows
```

### 3. Instalacja zależności

```bash
pip install -r requirements.txt
```

### 4. Konfiguracja API key

1. Skopiuj plik `.env.example` na `.env`:
```bash
cp .env.example .env
```

2. Edytuj plik `.env` i wstaw swój klucz API:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx
```

## Jak uzyskać API key? 🔑

1. Przejdź na https://console.anthropic.com/
2. Zaloguj się na swoje konto
3. W sekcji "API Keys" utwórz nowy klucz
4. Skopiuj klucz do pliku `.env`

## Użytkowanie 💻

### Podstawowe użycie

```bash
python translator.py dokument.pdf
```

Tworzy plik: `dokument_tłumaczenie.docx`

### Z własną nazwą pliku wyjściowego

```bash
python translator.py dokument.pdf moje_tlumaczenie.docx
```

## Przykład 📖

```bash
python translator.py jung_synchronicity.pdf
# Ekstrakcja tekstu z PDF...
# Tłumaczenie na polski...
# Zapis do Word...
# ✅ Tłumaczenie zakończone!
# 📁 Plik wyjściowy: jung_synchronicity_tłumaczenie.docx
```

## Jak to działa? 🔄

1. **Ekstrakcja** - Program czyta plik PDF i wydobywa tekst
2. **Podział** - Duże dokumenty dzielone są na części (maksymalnie 8000 znaków każda)
3. **Tłumaczenie** - Każda część jest tłumaczona za pomocą Claude API
4. **Formatowanie** - Tłumaczenie zapisywane do pliku Word z prawidłowym formatowaniem

## Cechy 🎯

- **Specjalizacja Jungowska** - System prompt dostosowany do terminologii psychologicznej
- **Zachowanie kontekstu** - Historia rozmowy Claude'a utrzymuje spójność między częściami
- **Automatyczne formatowanie** - Plik Word gotowy do edycji
- **Obsługa błędów** - Jasne komunikaty o błędach w przypadku problemów

## Limitacje ⚠️

- Jakość tłumaczenia zależy od jakości tekstu w PDF
- Dokumenty ze skanami (obrazami) mogą nie zostać przetłumaczone
- Ograniczenia Claude API mogą dotyczyć liczby zapytań na minutę

## Troubleshooting 🔧

### "ANTHROPIC_API_KEY not found"
- Sprawdź czy plik `.env` istnieje w katalogu głównym
- Upewnij się że wstawiłeś prawidłowy klucz API

### "PDF file not found"
- Sprawdź czy ścieżka do pliku jest prawidłowa
- Plik powinien być w tym samym katalogu lub podaj pełną ścieżkę

### Błędy podczas tłumaczenia
- Sprawdź czy masz dostęp do API Claude'a
- Sprawdź czy Twoje konto ma wystarczający limit zapytań

## Struktura projektu 📁

```
t-umacz-jung-pdf/
├── translator.py      # Główny skrypt
├── requirements.txt   # Zależności projektu
├── .env.example      # Szablon zmiennych środowiskowych
└── README.md         # Ta instrukcja
```

## Bezpieczeństwo 🔒

- **Nigdy nie udostępniaj** pliku `.env` z API key
- Plik `.env` jest ignorowany w `.gitignore`
- Klucz API jest bezpiecznie przechowywany lokalnie

## Koszt 💰

Program wykorzystuje Claude API, który jest płatny. Koszt zależy od:
- Liczby znaków w tłumaczonym tekście
- Modelu Claude'a (domyślnie: claude-3-5-sonnet-20241022)

Sprawdź aktualne ceny na https://www.anthropic.com/pricing

## Wsparcie 🆘

W przypadku problemów:
1. Sprawdź sekcję Troubleshooting powyżej
2. Upewnij się że wszystkie zależności są zainstalowane
3. Sprawdź czy plik PDF jest prawidłowy

## Licencja 📄

Projekt dostępny na licencji MIT

---

**Autor**: Rafał Nowak  
**Data utworzenia**: 2026  
**Status**: Aktywny rozwój
