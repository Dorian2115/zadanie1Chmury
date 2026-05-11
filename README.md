Aplikacja została napisana w języku Python przy użyciu frameworka Flask.

### Instrukcje i Polecenia 
**Uwaga:** Ze względu na specyfikację środowiska lokalnego, podczas budowania obrazu konieczne było użycie opcji `--network=host` w celu poprawnego pobrania zależności z pliku `requirements.txt`. Flaga ta została również zastosowana podczas uruchamiania kontenera.

1. **Budowanie obrazu:**
   `docker build --network=host -t aplikacja-pogodowa:v1.0 .`
2. **Uruchomienie kontenera:**
   `docker run -d --network=host --name pogoda aplikacja-pogodowa:v1.0`
3. **Uzyskanie informacji z logów:**
   `docker logs pogoda`
4. **Sprawdzenie warstw i rozmiaru obrazu:**
   `docker history aplikacja-pogodowa:v1.0`
   `docker images aplikacja-pogodowa:v1.0`

### Zrzuty Ekranu
Zrzuty ekranu do wykonanego zadania znajdują się w osobnym folderze w repozytorium
