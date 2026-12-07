# Meme Generator

Aplikacija omogoča nalaganje slike, vnos besedila (zgoraj in spodaj) in generiranje meme-a na podlagi teh uporabniških vnosov. Uporabljene so knjižnice Flask, Pillow in aplikacija deluje v Dockerju.

## Navodila za zagon z Dockerjem

Za delovanje potrebujemo nameščen Docker.
Za zagon aplikacije izvedemo ukaze:

```
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```

Aplikacijo nato odpremo v brskalniku na naslovu http://localhost:5000.
