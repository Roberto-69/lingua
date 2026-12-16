# Lingua

App in stile gioco per imparare e non dimenticare le lingue, partendo dall'italiano. Per grandi e piccini, con aiuti per DSA.

Sul sito funziona **senza IA**: corso già pronto (per ora inglese), ripasso, pronuncia, dialoghi guidati, verifiche con il voto e resoconto. I progressi restano sul dispositivo; con **Famiglia** (menu in alto, sul nome) si collegano i telefoni di casa con un codice, e il genitore vede i resoconti dei figli.

**Installarla sul telefono Android**: apri il sito con Chrome, menu ⋮ → *Installa app* (o *Aggiungi a schermata Home*).

## Aggiornare il sito
1. Copia qui il nuovo `index.html` dell'artifact.
2. `python tools/prepara_sito.py`
3. Commit e push: GitHub Pages pubblica da solo.

## Famiglia (sincronizzazione)
Database Firebase, progetto `lingua-dcb86` (piano gratuito, Europa). Accesso anonimo: niente email né password.
Le regole di sicurezza sono in `firestore.rules`: se si cambiano, incollarle in Firebase > Firestore Database > Regole > Pubblica.
La chiave `apiKey` nella pagina non è un segreto: protegge tutto il fatto che solo chi conosce il codice della famiglia legge e scrive.
